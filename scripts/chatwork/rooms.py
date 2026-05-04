#!/usr/bin/env python3
"""List Chatwork rooms. Usage: python rooms.py [--search KEYWORD]"""
import argparse
from _client import request


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--search", help="filter by name substring")
    args = p.parse_args()

    rooms = request("GET", "/rooms")
    for r in rooms:
        if args.search and args.search not in r["name"]:
            continue
        print(f"{r['room_id']}\t{r['name']}\t(unread: {r.get('unread_num', 0)})")


if __name__ == "__main__":
    main()
