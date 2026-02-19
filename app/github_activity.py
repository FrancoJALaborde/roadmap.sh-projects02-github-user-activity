#!/usr/bin/env python3
"""
Main CLI file for displaying recent activity of a GitHub user.
"""

import sys
from app.github_api import fetch_github_activity
from utils import format_activity, print_error

def main() -> None:
    if len(sys.argv) != 2:
        print_error("Use: python github_activity.py <github_username>")
        sys.exit(1)

    username = sys.argv[1]
    try:
        events = fetch_github_activity(username)
        if not events:
            print(f"No recent activity was found for the user. '{username}'.")
            sys.exit(0)
        for event in events:
            print(format_activity(event))
    except Exception as e:
        print_error(str(e))
        sys.exit(1)

if __name__ == "__main__":
    main()