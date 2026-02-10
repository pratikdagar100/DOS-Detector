import requests
import time
import socket
import statistics
import csv

# ---------------- CONFIGURATION ---------------- #
REQUEST_COUNT = 50      # Number of requests per scan
TIMEOUT = 2             # Seconds before request timeout
DELAY = 0.1             # Delay between requests (seconds)
LOG_FILE = "website_dos_log.csv"

# ---------------- RESOLVE DOMAIN TO IP ---------------- #
def resolve_target(target):
    try:
        return socket.gethostbyname(target)
    except socket.gaierror:
        return None

# ---------------- ANALYZE WEBSITE / IP ---------------- #
def analyze_target(target):
    response_times = []
    failures = 0

    for _ in range(REQUEST_COUNT):
        try:
            start = time.time()
            requests.get(f"http://{target}", timeout=TIMEOUT)
            response_times.append(time.time() - start)
        except requests.RequestException:
            failures += 1

        time.sleep(DELAY)

    return response_times, failures

# ---------------- DOS DETECTION LOGIC ---------------- #
def detect_dos(times, failures):
    if times:
        avg_time = statistics.mean(times)
    else:
        avg_time = float("inf")

    failure_rate = failures / REQUEST_COUNT

    if failure_rate > 0.4 or avg_time > 2:
        return "POSSIBLE_DOS"
    elif failure_rate > 0.15:
        return "SUSPICIOUS"
    else:
        return "NORMAL"

# ---------------- LOG RESULTS TO CSV ---------------- #
def log_result(target, ip, avg_time, fail_rate, status):
    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            time.ctime(),
            target,
            ip,
            round(avg_time, 2),
            round(fail_rate, 2),
            status
        ])

# ---------------- MAIN EXECUTION ---------------- #
def main():
    target = input("Enter website or IP address: ").strip()
    ip = resolve_target(target)

    if not ip:
        print("Invalid website or IP address.")
        return

    print("Scanning target, please wait...")

    times, failures = analyze_target(target)
    status = detect_dos(times, failures)

    avg_time = statistics.mean(times) if times else 0
    fail_rate = failures / REQUEST_COUNT

    print("\nScan Results")
    print("Target           :", target)
    print("Resolved IP      :", ip)
    print("Average Response :", round(avg_time, 2), "seconds")
    print("Failure Rate     :", round(fail_rate * 100, 2), "%")
    print("Status           :", status)

    log_result(target, ip, avg_time, fail_rate, status)

# ---------------- RUN PROGRAM ---------------- #
if __name__ == "__main__":
    main()
