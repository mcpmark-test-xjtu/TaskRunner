"""
Tests for utility functions
"""

import unittest
from taskrunner import retry, timeout


class TestRetry(unittest.TestCase):
    def test_retry_success(self):
        @retry(max_attempts=3)
        def succeeds():
            return "ok"
        
        result = succeeds()
        self.assertEqual(result, "ok")
    
    def test_retry_eventual_success(self):
        attempts = [0]
        
        @retry(max_attempts=3, delay=0.1)
        def fails_then_succeeds():
            attempts[0] += 1
            if attempts[0] < 2:
                raise ValueError("not yet")
            return "ok"
        
        result = fails_then_succeeds()
        self.assertEqual(result, "ok")
        self.assertEqual(attempts[0], 2)


class TestTimeout(unittest.TestCase):
    def test_timeout_not_exceeded(self):
        @timeout(seconds=1.0)
        def fast_func():
            return "done"
        
        result = fast_func()
        self.assertEqual(result, "done")


if __name__ == "__main__":
    unittest.main()

