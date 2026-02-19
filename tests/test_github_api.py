import unittest
from unittest.mock import patch, MagicMock
import json
import urllib.error
from app.github_api import fetch_github_activity

class TestGithubAPI(unittest.TestCase):
    @patch("urllib.request.urlopen")
    def test_fetch_github_activity_success(self, mock_urlopen):
        # Simulates a successful API response
        mock_response = MagicMock()
        mock_response.status = 200
        mock_response.read.return_value = json.dumps([{"type": "PushEvent"}]).encode("utf-8")
        mock_urlopen.return_value.__enter__.return_value = mock_response

        events = fetch_github_activity("someuser")
        self.assertIsInstance(events, list)
        self.assertEqual(events[0]["type"], "PushEvent")

    @patch("urllib.request.urlopen")
    def test_fetch_github_activity_user_not_found(self, mock_urlopen):
        # Simulates a 404 error (user not found)
        mock_urlopen.side_effect = urllib.error.HTTPError(
            url=None, code=404, msg="Not Found", hdrs=None, fp=None
        )
        with self.assertRaises(Exception) as context:
            fetch_github_activity("nonexistentuser")
        self.assertIn("User 'nonexistentuser' not found", str(context.exception))

    @patch("urllib.request.urlopen")
    def test_fetch_github_activity_http_error(self, mock_urlopen):
        # Simulate another HTTP error
        mock_urlopen.side_effect = urllib.error.HTTPError(
            url=None, code=500, msg="Internal Server Error", hdrs=None, fp=None
        )
        with self.assertRaises(Exception) as context:
            fetch_github_activity("someuser")
        self.assertIn("http error: 500", str(context.exception).lower())

    @patch("urllib.request.urlopen")
    def test_fetch_github_activity_url_error(self, mock_urlopen):
        # Simulate a connection error
        mock_urlopen.side_effect = urllib.error.URLError("Connection refused")
        with self.assertRaises(Exception) as context:
            fetch_github_activity("someuser")
        self.assertIn("Connection error", str(context.exception))

    @patch("urllib.request.urlopen")
    def test_fetch_github_activity_unexpected_error(self, mock_urlopen):
        # Simulate an unexpected error
        mock_urlopen.side_effect = Exception("Unexpected error")
        with self.assertRaises(Exception) as context:
            fetch_github_activity("someuser")
        self.assertIn("Unexpected error", str(context.exception))

if __name__ == "__main__":
    unittest.main()