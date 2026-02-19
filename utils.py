"""
Auxiliary functions for formatting output and displaying errors.
"""

from typing import Dict, Any

def format_activity(event: Dict[str, Any]) -> str:
    """
    Format a GitHub event into a readable string.
    Args:
        event (Dict[str, Any]): GitHub Event.
    Returns:
        str: Readable description of the event.
    """
    event_type = event.get("type", "")
    repo = event.get("repo", {}).get("name", "")
    payload = event.get("payload", {})

    if event_type == "PushEvent":
        commits = payload.get("size", 0)
        return f"Pushed {commits} commit(s) to {repo}"
    elif event_type == "IssuesEvent":
        action = payload.get("action", "performed")
        return f"{action.capitalize()} an issue in {repo}"
    elif event_type == "IssueCommentEvent":
        return f"Commented on an issue in {repo}"
    elif event_type == "PullRequestEvent":
        action = payload.get("action", "performed")
        return f"{action.capitalize()} a pull request in {repo}"
    elif event_type == "WatchEvent":
        return f"Starred {repo}"
    elif event_type == "ForkEvent":
        return f"Forked {repo}"
    elif event_type == "CreateEvent":
        ref_type = payload.get("ref_type", "repository")
        return f"Created a new {ref_type} in {repo}"
    elif event_type == "DeleteEvent":
        ref_type = payload.get("ref_type", "repository")
        return f"Deleted a {ref_type} in {repo}"
    else:
        return f"{event_type} in {repo}"

def print_error(message: str) -> None:
    """
    Prints an error message in red.
    Args:
        message (str): Error message.
    """
    print(f"\033[91mError: {message}\033[0m")