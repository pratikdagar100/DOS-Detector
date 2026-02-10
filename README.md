# Website / IP Based DoS Attack Detection System

## Project Overview
This project is a Python-based system that detects possible Denial-of-Service (DoS) attack symptoms on any given website or IP address.  
It works from the client side by analyzing response time and request failure rate using controlled and ethical HTTP requests.

The system does **not perform any attack**. It only monitors availability and abnormal behavior.

---

## Objectives
- Analyze the availability of a website or IP address
- Measure response time and failure rate
- Detect possible DoS conditions
- Log results for further analysis
- Follow ethical cybersecurity practices

---

## Features
- Accepts both website domain and IP address as input
- Resolves domain name to IP automatically
- Sends controlled HTTP requests
- Calculates average response time
- Computes request failure rate
- Classifies target status as:
  - NORMAL
  - SUSPICIOUS
  - POSSIBLE_DOS
- Logs scan results into a CSV file

---

## Technologies Used
- Python 3
- requests
- socket
- time
- statistics
- csv

---

## How the System Works
1. User enters a website URL or IP address
2. The system resolves the domain to an IP address
3. Controlled HTTP requests are sent to the target
4. Response time for each request is measured
5. Failed requests are counted
6. Average response time and failure rate are calculated
7. Detection rules are applied
8. Result is displayed and logged

---

## Detection Logic
- High failure rate indicates possible service unavailability
- Slow average response time indicates congestion
- Combined analysis is used to detect DoS symptoms

---

## Scan Configuration
- Number of requests per scan: 50
- Timeout per request: 2 seconds
- Delay between requests: 0.1 seconds
- Total scan duration: Approximately 5–7 seconds

---

## Output
The program displays:
- Target website or IP
- Resolved IP address
- Average response time
- Failure rate
- Detection status

It also logs results in a CSV file for record keeping.

---

## How to Run the Project

### Prerequisites
- Python 3 installed
- Internet connection

### Install Dependency
