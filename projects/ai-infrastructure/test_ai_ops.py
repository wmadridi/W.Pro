import unittest
from unittest.mock import patch
from ai_ops import classify, retrieve, answer, probe

class AIOpsTests(unittest.TestCase):
    def test_triage_network(self):
        self.assertEqual(classify("dns resolution timeout")["category"], "network")
    def test_triage_unknown(self):
        self.assertEqual(classify("unseenword")["category"], "unknown")
    def test_runbook_retrieval(self):
        self.assertEqual(retrieve("DNS resolution")[0]["source"], "DNS resolution")
    def test_runbook_no_model(self):
        self.assertTrue(answer("DNS resolution")["review_required"])
    @patch("ai_ops.local_request", return_value={"data":[{"id":"test-model"}]})
    def test_monitoring(self, request):
        self.assertTrue(probe()["reachable"])
    @patch("ai_ops.local_request", side_effect=OSError("offline"))
    def test_offline(self, request):
        self.assertFalse(probe()["reachable"])
    @patch("ai_ops.local_request", return_value={"choices":[{"message":{"content":"Check DNS."}}]})
    def test_local_generation(self, request):
        self.assertEqual(answer("DNS resolution", "test-model")["answer"], "Check DNS.")

if __name__ == "__main__":
    unittest.main()
