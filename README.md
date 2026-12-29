# Cloud Load Balancing and Fault-Tolerance System

**COE 452 — Cloud Computing | KFUPM**

## Project Overview

This project focuses on designing, implementing, and evaluating a load-balanced containerized web application using Docker and Nginx. The main objective is to investigate how load balancing and horizontal scaling affect application performance, resource utilization, and fault tolerance under different workloads.

A lightweight task-processing web application was developed using Python Flask and deployed across three Docker containers. Nginx acts as a reverse proxy and load balancer, distributing incoming requests among the available application instances.

The system was evaluated using Locust to simulate different workloads and measure response time, throughput, and request failures.

## System Architecture

```text
                      Client / Locust
                            |
                            v
                    Nginx Load Balancer
                         Port 8080
                            |
              +-------------+-------------+
              |             |             |
              v             v             v
         Flask App 1   Flask App 2   Flask App 3
          Container     Container     Container
              |             |             |
              +-------------+-------------+
                     Docker Network
```

All containers run inside an Ubuntu virtual machine.

## Technologies Used

- **Python Flask:** Web application development.
- **Gunicorn:** Application server.
- **Docker:** Application containerization.
- **Docker Compose:** Multi-container deployment.
- **Nginx:** Load balancing and reverse proxy.
- **Locust:** Performance and workload testing.
- **Docker Stats:** CPU and memory monitoring.
- **Ubuntu:** Deployment environment.

## Application Features

The web application provides a simple computational service that calculates the square of a user-provided number.

Each response displays:

- The calculation result.
- The server instance that processed the request.
- The processing time.

The application also provides a health-check endpoint for verifying server availability.

## Running the Project

### Prerequisites

Docker and Docker Compose must be installed and running.

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2. Build and start the containers

```bash
sudo docker compose up -d --build
```

### 3. Verify the running containers

```bash
sudo docker compose ps
```

### 4. Access the web application

Open:

```text
http://localhost:8080
```

### 5. Test load balancing

```bash
for i in $(seq 1 9); do
    curl -s http://localhost:8080/health
    echo
done
```

The responses should identify different application servers.

## Performance Experiments

Four experiments were conducted to evaluate the system.

### Experiment 1 — Horizontal Scaling

Compared configurations using one, two, and three application servers under the same workload.

| Servers | Average Response Time | Throughput |
|---|---:|---:|
| 1 | 1001.44 ms | 11.58 req/s |
| 2 | 93.30 ms | 18.16 req/s |
| 3 | 51.24 ms | 18.79 req/s |

Increasing the number of application instances reduced average response time by approximately **94.9%** and improved throughput by **62.3%** in the tested environment.

### Experiment 2 — Increasing Workload

Evaluated the system with 10, 30, and 60 simulated users.

The results showed that throughput increased with workload, while response time increased significantly at higher traffic levels.

### Experiment 3 — Load-Balancing Strategies

Compared two Nginx strategies:

- **Round Robin:** Distributes requests sequentially among available servers.
- **Least Connections:** Selects the server with the fewest active connections.

Both strategies demonstrated similar performance under the tested workload.

### Experiment 4 — Fault Tolerance

Simulated an application-server failure by stopping one Docker container while requests were being generated.

The remaining servers continued processing requests. During the experiment, Locust recorded **2,203 requests with zero reported failures**, although some requests experienced increased latency.

## Running Performance Tests

Install Locust in a Python virtual environment, then execute:

```bash
locust -f locustfile.py --headless \
  -u 30 -r 5 -t 60s \
  --host http://localhost:8080
```

To save the results:

```bash
locust -f locustfile.py --headless \
  -u 30 -r 5 -t 60s \
  --host http://localhost:8080 \
  --csv results/test
```

## Fault-Tolerance Demonstration

Stop one application container:

```bash
sudo docker compose stop app2
```

Verify that the remaining servers continue processing requests.

Restart the container:

```bash
sudo docker compose start app2
```

## Key Findings

- Horizontal scaling improved application performance in the tested environment.
- Load balancing distributed requests across multiple application instances.
- Round Robin and Least Connections achieved comparable performance.
- The system continued processing requests during an individual application-container failure.
- Performance remained limited by the resources of the shared Ubuntu VM.

## Limitations and Future Work

The system currently runs on a single virtual machine, and Nginx remains a single point of failure.

Future improvements could include Kubernetes-based auto-scaling, deployment across multiple hosts, redundant load balancers, automated resource monitoring, and more extensive performance experiments.

## Project Information

**Course:** COE 452 — Cloud Computing  
**University:** King Fahd University of Petroleum & Minerals (KFUPM)  
**Team ID:** 05  
**Project:** Performance and Fault-Tolerance Evaluation of a Load-Balanced Containerized Web Application

## Acknowledgment

This project was developed as part of the COE 452 Cloud Computing course at KFUPM.
