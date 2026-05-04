#!/usr/bin/env python3
"""Send a message. Usage: python send.py --room ROOM_ID --message "text" """
import argparse
from _client import request


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--room", required=True, type=int)
    p.add_argument("--message", required=True)
    p.add_argument("--self-unread", action="store_true", help="mark as unread for self")
    args = p.parse_args()

    body = {"body": args.message}
    if args.self_unread:
        body["self_unread"] = "1"
    res = request("POST", f"/rooms/{args.room}/messages", body=body)
    print(f"sent: message_id={res['message_id']}")


if __name__ == "__main__":
    main()
