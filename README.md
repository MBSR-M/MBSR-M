<p align="center">
  <img src="./assets/profile-banner.svg" alt="Mubashir • Software for connected systems" width="100%">
</p>

# Hi, I’m Mubashir

I build Python tools for smart-meter operations, connected devices, and event-driven data systems. I’m especially interested in what happens between a device sending an event and someone being able to act on it.

### What I work on

| Focus | What interests me |
| :--- | :--- |
| **Secure data communication** | How devices and gateways establish trust, protect telemetry, and make published data traceable. |
| **Smart utility systems** | Smart-meter reads, event monitoring, operational reporting, and repeatable tests for head-end systems (HES). |
| **Grid computing & distributed systems** | Exploring how to schedule, retry, and observe workloads across multiple nodes, from edge devices to cloud workers. |
| **Event-driven backends** | Python and Java APIs, Kafka and RabbitMQ messaging, and pipelines designed for duplicate or late events. |

### From meter to insight

An illustrative path from field telemetry to the tools that engineers use to investigate it.

```mermaid
flowchart LR
    Meter[Smart meter] -->|Readings and events| Gateway[Gateway]
    Gateway -->|Device data| HES[Head-end system]
    HES --> Stream[Event pipeline]
    Stream --> Tools[APIs and dashboards]
    classDef edge fill:#11344a,stroke:#63dfcf,color:#eefcff;
    classDef service fill:#222e50,stroke:#88b8ff,color:#f2f6ff;
    class Meter,Gateway edge;
    class HES,Stream,Tools service;
```

### Professional experience

- **CyanConnode · Assistant Manager, System Integration** (2024–present). My current focus is smart-metering integration and the software around it: head-end systems, meter reads, event monitoring, and operational tooling.
- **Thomson Digital · Technical Lead** (2023–2024). Led the migration of an exam-prep backend from Python to Java APIs. Built microservices on AWS ECS with RabbitMQ and wrote data-migration tooling for a move from MySQL to MongoDB Atlas. Also worked on PDF extraction and generative AI prototypes.
- **Python API consulting** (2021–2023). Built REST APIs with FastAPI, Django REST Framework, and Flask, and worked with Redis, AWS Lambda, and S3.

<details>
<summary><strong>Earlier roles and education</strong></summary>

- **Web Developer · SI Technologies** (2019–2021): Python backend development, automated testing, performance tuning, and AWS deployments.
- **SharePoint Developer · CMS Info Systems** (2016–2018): C# components, document workflows, and publishing approvals.
- **Network Engineer · NetConnectGlobal** (2015–2016): network monitoring, connectivity troubleshooting, and operations documentation.
- **IT Support Specialist · KnoahSoft** (2013–2014): software and hardware troubleshooting, deployment support, and product training.
- **Education:** MSc in Computer Networking, University of Bedfordshire; BTech in Computer Science, Jawaharlal Nehru Technological University.

</details>

### Selected projects

| Project | What it does |
| :--- | :--- |
| **Meter Mesh Studio** · Personal lab | A visual smart-meter test bench. Model meters, mesh links, and gateways, then exercise synthetic readings and events with a test HES over DLMS/COSEM. |
| [**GridSentinel**](https://github.com/MBSR-M/gridsentinel) | A smart-meter operations project that brings together meter data, messaging, and monitoring. |
| [**GridTrust Secure Protocol**](https://github.com/MBSR-M/GridTrust-Secure-Protocol-GTSP-) | A Python-first experiment in secure communication between devices and gateways. |
| [**KafkaIgnite**](https://github.com/MBSR-M/kafkaignite) | A Python Kafka producer library for publishing events to streaming pipelines. |
| [**Latencify**](https://github.com/MBSR-M/latencify) | An experiment in edge content delivery using Kafka for updates and Redis for caching. |

### Stack

| Area | Tools I’ve worked with |
| :--- | :--- |
| **APIs & services** | Python, FastAPI, Flask, Django REST Framework, Java, Spring Boot |
| **Messaging & storage** | Kafka, RabbitMQ, Redis, MySQL, PostgreSQL, MongoDB Atlas |
| **Cloud & deployment** | AWS ECS, Lambda, S3, Docker, Linux |
| **Meter lab** | DLMS/COSEM, topology simulation, Raspberry Pi |

### Latest project activity

[![Project activity refresh](https://github.com/MBSR-M/MBSR-M/actions/workflows/refresh-profile.yml/badge.svg?branch=master)](https://github.com/MBSR-M/MBSR-M/actions/workflows/refresh-profile.yml)

<!-- activity:start -->
| Public project | Last push (UTC) |
| :--- | :--- |
| [GridTrust Secure Protocol](https://github.com/MBSR-M/GridTrust-Secure-Protocol-GTSP-) | 09 Dec 2026 |
| [GridSentinel](https://github.com/MBSR-M/gridsentinel) | 09 Oct 2026 |
| [KafkaIgnite](https://github.com/MBSR-M/kafkaignite) | 14 Mar 2025 |
| [Latencify](https://github.com/MBSR-M/latencify) | 10 Sep 2024 |
<!-- activity:end -->

[Explore my GitHub repositories →](https://github.com/MBSR-M?tab=repositories)
