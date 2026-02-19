"""
Module for interacting with the GitHub public API.
"""

import urllib.request
import json
from typing import List, Dict, Any

GITHUB_EVENTS_URL = "https://api.github.com/users/{username}/events"

def fetch_github_activity(username: str) -> List[Dict[str, Any]]:
    """
    Gets the recent activity of a GitHub user.
    Args:
        username (str): Username in GitHub.
    Returns:
        List[Dict[str, Any]]: List of recent events.
    Raises:
        Exception: If an error occurs while retrieving the data.
    """
    url = GITHUB_EVENTS_URL.format(username=username)
    try:
        with urllib.request.urlopen(url) as response:
            if response.status != 200:
                raise Exception(f"Error retrieving data from GitHub (status {response.status})")
            data = response.read()
            events = json.loads(data)
            return events
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise Exception(f"User '{username}' not found on GitHub.")
        else:
            raise Exception(f"HTTP error: {e.code}")
    except urllib.error.URLError as e:
        raise Exception(f"Connection error: {e.reason}")
    except Exception as e:
        raise Exception(f"Unexpected error: {str(e)}")