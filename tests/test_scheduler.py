"""
Tests for scheduler functionality
"""

import unittest
from datetime import timedelta
from taskrunner import Scheduler, ScheduleType


class TestScheduler(unittest.TestCase):
    def test_schedule_task(self):
        scheduler = Scheduler()
        task = scheduler.schedule("cleanup", lambda: None, ScheduleType.DAILY)
        self.assertEqual(task.name, "cleanup")
        self.assertEqual(task.schedule_type, ScheduleType.DAILY)
    
    def test_unschedule_task(self):
        scheduler = Scheduler()
        scheduler.schedule("temp", lambda: None, ScheduleType.ONCE)
        result = scheduler.unschedule("temp")
        self.assertTrue(result)
        self.assertNotIn("temp", scheduler.scheduled_tasks)
    
    def test_get_pending(self):
        scheduler = Scheduler()
        scheduler.schedule("ready", lambda: None, ScheduleType.ONCE)
        pending = scheduler.get_pending()
        self.assertEqual(len(pending), 1)


if __name__ == "__main__":
    unittest.main()

