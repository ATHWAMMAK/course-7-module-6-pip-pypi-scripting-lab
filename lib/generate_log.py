import sys
from datetime import datetime

import requests

API_URL = "https://jsonplaceholder.typicode.com/posts/{post_id}"


def fetch_data(post_id=1, timeout=10):
    """Fetch a post from the API. Returns a dict, or {} on any failure."""
    try:
        response = requests.get(API_URL.format(post_id=post_id), timeout=timeout)
        if response.status_code == 200:
            return response.json()
        print(f"Warning: API returned status {response.status_code}")
    except requests.RequestException as exc:
        print(f"Warning: request failed: {exc}")
    return {}


def generate_log(log_data):
    """Write each entry in log_data to log_YYYYMMDD.txt and return the filename.

    Raises ValueError if log_data is not a list.
    """
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list of strings")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def main():
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    entries = [
        "User logged in",
        "User updated profile",
        "Report exported",
        f"Fetched post title: {title}",
    ]
    generate_log(entries)
    return 0


if __name__ == "__main__":
    sys.exit(main())