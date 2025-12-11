"""
Tests for core task runner functionality
"""

import unittest
from taskrunner import Task, TaskRunner, TaskStatus


class TestTask(unittest.TestCase):
    def test_task_creation(self):
        task = Task(name="test", func=lambda: 42)
        self.assertEqual(task.name, "test")
        self.assertEqual(task.status, TaskStatus.PENDING)
    
    def test_task_run_success(self):
        task = Task(name="test", func=lambda: 42)
        result = task.run()
        self.assertEqual(result, 42)
        self.assertEqual(task.status, TaskStatus.SUCCESS)
    
    def test_task_run_failure(self):
        def failing_func():
            raise ValueError("test error")
        
        task = Task(name="fail", func=failing_func)
        with self.assertRaises(ValueError):
            task.run()
        self.assertEqual(task.status, TaskStatus.FAILED)


class TestTaskRunner(unittest.TestCase):
    def test_add_task(self):
        runner = TaskRunner()
        task = runner.add_task("greet", lambda: "hello")
        self.assertEqual(len(runner.tasks), 1)
        self.assertEqual(task.name, "greet")
    
    def test_run_all(self):
        runner = TaskRunner()
        runner.add_task("t1", lambda: 1)
        runner.add_task("t2", lambda: 2)
        results = runner.run_all()
        self.assertEqual(results["t1"], 1)
        self.assertEqual(results["t2"], 2)
    
    def test_get_task(self):
        runner = TaskRunner()
        runner.add_task("find_me", lambda: None)
        task = runner.get_task("find_me")
        self.assertIsNotNone(task)
        self.assertEqual(task.name, "find_me")


if __name__ == "__main__":
    unittest.main()

