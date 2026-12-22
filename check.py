#!/usr/bin/env python3
"""Check every link and the alphabetical order. Standard library only.

Usage: python3 check.py            links and order
       python3 check.py --offline  order only
"""
import concurrent.futures
import csv
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Sites that refuse scripts answer with these; open such links by hand.
UNSURE = {401, 403, 405, 429}
AGENT = "Mozilla/5.0 (compatible; awesome-ads-mcp link check)"


def status(url, hops=5):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status
    except urllib.error.HTTPError as error:
        # Python before 3.11 does not follow 308 by itself.
        location = error.headers.get("Location")
        if error.code in (307, 308) and location and hops:
            return status(urllib.parse.urljoin(url, location), hops - 1)
        return error.code
    except Exception as error:
        return str(error)


def order_problems(text):
    problems, heading, previous = [], "", None
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("#"):
            heading, previous = line.lstrip("# "), None
            continue
        match = re.match(r"- \[(.+?)\]\(", line)
        if not match:
            continue
        name = match.group(1)
        if previous and name.casefold() < previous.casefold():
            problems.append(f'line {number}, {heading}: "{name}" should come before "{previous}"')
        previous = name
    return problems


def main():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    links = set(re.findall(r"\]\((https?://[^)\s]+)\)", readme))
    with open(ROOT / "data.csv", newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    listed = {row["url"] for row in rows}
    problems = order_problems(readme)
    problems += [f"in data.csv but not README.md: {url}" for url in sorted(listed - links)]
    bullets = set(re.findall(r"^- \[.+?\]\((https?://[^)\s]+)\)", readme, re.M))
    problems += [f"in README.md but not data.csv: {url}" for url in sorted(bullets - listed)]

    unsure = []
    if "--offline" not in sys.argv:
        urls = sorted(links | listed)
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            for url, code in zip(urls, pool.map(status, urls)):
                if code in UNSURE:
                    unsure.append(f"{code} {url}")
                elif not (isinstance(code, int) and code < 400):
                    problems.append(f"broken link ({code}): {url}")
        print(f"checked {len(urls)} links")

    print(f"{len(rows)} entries")
    if unsure:
        print("\nCould not check (open by hand):")
        print("\n".join("  " + item for item in unsure))
    if problems:
        print("\nProblems:")
        print("\n".join("  " + item for item in problems))
        return 1
    print("\nNo problems found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
