"""Refresh the profile's activity table from selected public GitHub repositories."""
from datetime import datetime
import argparse
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

OWNER = "MBSR-M"
PROJECTS = {
    "gridsentinel": "GridSentinel",
    "GridTrust-Secure-Protocol-GTSP-": "GridTrust Secure Protocol",
    "kafkaignite": "KafkaIgnite",
    "latencify": "Latencify",
}
START = "<!-- activity:start -->"
END = "<!-- activity:end -->"

def fetch():
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "mbsr-profile-refresh",
               "X-GitHub-Api-Version": "2022-11-28"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    for slug in PROJECTS:
        with urlopen(Request(f"https://api.github.com/repos/{OWNER}/{slug}", headers=headers), timeout=20) as response:
            yield json.load(response)

def render(repositories):
    rows = []
    for repo in repositories:
        slug = repo["name"]
        if slug not in PROJECTS or repo.get("private") is not False or repo.get("archived") or repo.get("fork"):
            continue
        if repo["full_name"].casefold() != f"{OWNER}/{slug}".casefold() or not repo.get("pushed_at"):
            continue
        pushed = datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
        rows.append((pushed, slug))
    if not rows:
        raise ValueError("No selected public repositories found; leaving README unchanged")
    lines = ["| Public project | Last push (UTC) |", "| :--- | :--- |"]
    for pushed, slug in sorted(rows, reverse=True):
        lines.append(f"| [{PROJECTS[slug]}](https://github.com/{OWNER}/{slug}) | {pushed:%d %b %Y} |")
    return "\n".join(lines)

def replace_block(readme, block):
    if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(START) > readme.index(END):
        raise ValueError("Expected one ordered pair of activity markers")
    return readme[:readme.index(START)] + START + "\n" + block + "\n" + readme[readme.index(END):]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", type=Path, help="Optional public API JSON array for local testing")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[2] / "README.md"
    old = path.read_text(encoding="utf-8")
    repositories = json.loads(args.snapshot.read_text(encoding="utf-8")) if args.snapshot else fetch()
    new = replace_block(old, render(repositories))
    if new != old:
        path.write_text(new, encoding="utf-8")

if __name__ == "__main__":
    main()
