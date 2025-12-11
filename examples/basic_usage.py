"""
Basic usage example for TaskRunner
"""

from taskrunner import TaskRunner, Task, TaskStatus


def main():
    # Create a task runner
    runner = TaskRunner(max_workers=2)
    
    # Add some tasks
    runner.add_task("greet", lambda name: f"Hello, {name}!", "World")
    runner.add_task("calculate", lambda x, y: x + y, 10, 20)
    runner.add_task("echo", lambda msg: msg, msg="Echo message")
    
    # Run all tasks
    results = runner.run_all()
    
    # Print results
    for name, result in results.items():
        task = runner.get_task(name)
        print(f"Task '{name}': {task.status.value} -> {result}")


if __name__ == "__main__":
    main()

