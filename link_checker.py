
import requests
import csv
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def check_website(url):
    start_time = time.time()

    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True
        )

        response_time = round(time.time() - start_time, 2)

        return [
            url,
            response.status_code,
            "UP" if response.ok else "HTTP ERROR",
            response_time
        ]

    except requests.RequestException as error:
        response_time = round(time.time() - start_time, 2)

        return [
            url,
            "N/A",
            "DOWN",
            response_time
        ]


def main():
    try:
        with open("websites.txt", "r") as file:
            websites = [
                line.strip()
                for line in file
                if line.strip()
            ]

    except FileNotFoundError:
        print("websites.txt file not found!")
        return

    if not websites:
        print("No website URLs found!")
        return

    results = []

    print("\nChecking websites...\n")

    with ThreadPoolExecutor(max_workers=5) as executor:
        tasks = [
            executor.submit(check_website, url)
            for url in websites
        ]

        for task in as_completed(tasks):
            result = task.result()
            results.append(result)

            print(
                f"{result[0]} | "
                f"Status: {result[1]} | "
                f"{result[2]} | "
                f"{result[3]} sec"
            )

    with open("link_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Website",
            "Status Code",
            "Result",
            "Response Time (Seconds)"
        ])

        writer.writerows(results)

    print("\nReport saved as link_report.csv")


if __name__ == "__main__":
    main()
