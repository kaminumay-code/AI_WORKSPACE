#!/usr/bin/env python3
"""Fetch messages. Usage: python fetch.py --room ROOM_ID [--all]
Default returns only unread/new messages since last call (Chatwork API spec).
Use --all to force fetching latest 100."""
import argparse
from _client import request


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--room", required=True, type=int)
    p.add_argument("--all", action="store_true", help="force fetch latest 100")
    args = p.parse_args()

    params = {"force": "1"} if args.all else None
    msgs = request("GET", f"/rooms/{args.room}/messages", params=params)
    if not msgs:
        print("(no new messages)")
        return
    for m in msgs:
        account = m["account"]["name"]
        ts = m["send_time"]
        print(f"--- [{m['message_id']}] {account} @{ts} ---")
        print(m["body"])
        print()


if __name__ == "__main__":
    main()
