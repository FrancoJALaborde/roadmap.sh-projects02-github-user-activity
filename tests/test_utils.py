import unittest
from utils import format_activity

class TestUtils(unittest.TestCase):
    def test_format_push_event(self):
        event = {
            "type": "PushEvent",
            "repo": {"name": "user/repo"},
            "payload": {"size": 2}
        }
        self.assertEqual(format_activity(event), "Pushed 2 commit(s) to user/repo")

    def test_format_issues_event(self):
        event = {
            "type": "IssuesEvent",
            "repo": {"name": "user/repo"},
            "payload": {"action": "opened"}
        }
        self.assertEqual(format_activity(event), "Opened an issue in user/repo")

    def test_format_issue_comment_event(self):
        event = {
            "type": "IssueCommentEvent",
            "repo": {"name": "user/repo"},
            "payload": {}
        }
        self.assertEqual(format_activity(event), "Commented on an issue in user/repo")

    def test_format_pull_request_event(self):
        event = {
            "type": "PullRequestEvent",
            "repo": {"name": "user/repo"},
            "payload": {"action": "closed"}
        }
        self.assertEqual(format_activity(event), "Closed a pull request in user/repo")

    def test_format_watch_event(self):
        event = {
            "type": "WatchEvent",
            "repo": {"name": "user/repo"},
            "payload": {}
        }
        self.assertEqual(format_activity(event), "Starred user/repo")

    def test_format_fork_event(self):
        event = {
            "type": "ForkEvent",
            "repo": {"name": "user/repo"},
            "payload": {}
        }
        self.assertEqual(format_activity(event), "Forked user/repo")

    def test_format_create_event(self):
        event = {
            "type": "CreateEvent",
            "repo": {"name": "user/repo"},
            "payload": {"ref_type": "branch"}
        }
        self.assertEqual(format_activity(event), "Created a new branch in user/repo")

    def test_format_delete_event(self):
        event = {
            "type": "DeleteEvent",
            "repo": {"name": "user/repo"},
            "payload": {"ref_type": "tag"}
        }
        self.assertEqual(format_activity(event), "Deleted a tag in user/repo")

    def test_format_unknown_event(self):
        event = {
            "type": "UnknownEvent",
            "repo": {"name": "user/repo"},
            "payload": {}
        }
        self.assertEqual(format_activity(event), "UnknownEvent in user/repo")

if __name__ == "__main__":
    unittest.main()