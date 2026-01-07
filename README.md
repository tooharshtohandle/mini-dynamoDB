# Mini DynamoDB
**Dynamo-Inspired Distributed Key–Value Store with Tunable Consistency**

## Overview
Mini DynamoDB is a **distributed key–Value store** inspired by Amazon’s Dynamo-style architecture. The system is designed to demonstrate core distributed systems concepts such as **partitioning, replication, fault tolerance, and tunable consistency**.

Implemented in **Python**, this project focuses on achieving high availability and scalability using **consistent hashing**, **quorum-based reads and writes**, and robust failure-handling mechanisms.

---

## Key Features
- **Consistent Hashing for Partitioning**
  - Evenly distributes keys across nodes
  - Minimizes data movement during node joins or failures
- **Replication Across Nodes**
  - Replicates data to multiple nodes for fault tolerance
- **Tunable Consistency Model**
  - Quorum-based read/write operations
  - Supports **eventual consistency** and **strong consistency**
- **Fault Tolerance & High Availability**
  - Health checks to monitor node status
  - Automatic failover handling during node failures
  - Conflict detection and resolution mechanisms
- **Test-Driven Design**
  - Comprehensive unit tests covering consistency, replication, and failure scenarios

---

## System Architecture
- **Client Layer**
  - Issues read and write requests with configurable consistency levels
- **Coordinator Node**
  - Determines responsible nodes using consistent hashing
  - Manages quorum logic for read/write operations
- **Storage Nodes**
  - Store replicated key–value data
  - Respond to health checks and replication requests

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/mini-dynamodb.git
   cd mini-dynamodb
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the System

1. **Start the coordinator:**
   ```bash
   uvicorn coordinator:app --port 8000
   ```

2. **Start the storage nodes in separate terminals:**
   ```bash
   NODE_ID="localhost:7001" uvicorn node:app --port 7001
   ```
   ```bash
   NODE_ID="localhost:7002" uvicorn node:app --port 7002
   ```
   ```bash
   NODE_ID="localhost:7003" uvicorn node:app --port 7003
   ```

---

## Usage

### Storing a Key-Value Pair

- **Eventual Consistency (Default)**
  ```bash
  python client.py put mykey myvalue
  ```

- **Strong Consistency**
  ```bash
  python client.py put mykey myvalue --consistency strong
  ```

### Retrieving a Key

- **Eventual Consistency (Default)**
  ```bash
  python client.py get mykey
  ```

- **Strong Consistency**
  ```bash
  python client.py get mykey --consistency strong
  ```

---

## Tech Stack
- **Language:** Python
- **Distributed Systems Concepts:**
  - Consistent hashing
  - Replication
  - Quorum-based consistency
  - Failure detection and recovery
- **Testing:** Python unit testing framework

---

## Consistency Model
- **Strong Consistency**
  - Read and write quorums ensure latest data is returned
- **Eventual Consistency**
  - Prioritizes availability and low latency
  - Background reconciliation ensures convergence over time

---

## Fault Handling
- Node health monitoring and heartbeat checks
- Graceful degradation during node outages
- Conflict resolution to reconcile divergent replicas after recovery

---

## Current Limitations
- Designed as an educational prototype, not production-ready
- No persistent on-disk storage (in-memory implementation)
- Simplified networking and cluster management

---

## Future Enhancements
- Add persistent storage (e.g., WAL, SSTables)
- Implement hinted handoff and read repair
- Support vector clocks for advanced conflict resolution
- Introduce dynamic node scaling and rebalancing

---

## Disclaimer
This project is intended to demonstrate distributed systems fundamentals inspired by Dynamo-style architectures. It is not intended for production use.
