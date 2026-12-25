#!/usr/bin/env python3
"""Summarise an Apache/Nginx access log (common or combined format).

Usage: python3 log_analyzer.py access.log
"""
import re
import sys
from collections import Counter

# IP ... [time] "METHOD /path PROTOCOL" status
LINE = re.compile(r'^(\S+) \S+ \S+ \[[^\]]+\] "\S+ (\S+)[^"]*" (\d{3})')


def analyze(path):
    ips, pages, not_found = Counter(), Counter(), Counter()
    total = skipped = 0

    with open(path, errors="replace") as f:
        for line in f:
            match = LINE.match(line)
            if not match:
                skipped += 1
                continue
            ip, page, status = match.groups()
            total += 1
            ips[ip] += 1
            pages[page] += 1
            if status == "404":
                not_found[page] += 1

    return total, skipped, ips, pages, not_found


def print_top(title, counter):
    print(f"\n{title}")
    for name, count in counter.most_common(5):
        print(f"  {count:>6}  {name}")


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 log_analyzer.py <log_file>")

    try:
        total, skipped, ips, pages, not_found = analyze(sys.argv[1])
    except OSError as e:
        sys.exit(f"Could not read log file: {e}")

    print(f"Requests parsed: {total}")
    print(f"Lines skipped:   {skipped}")
    print(f"404 errors:      {sum(not_found.values())}")
    print_top("Top pages", pages)
    print_top("Top IP addresses", ips)
    print_top("Top missing pages (404)", not_found)


if __name__ == "__main__":
    main()
