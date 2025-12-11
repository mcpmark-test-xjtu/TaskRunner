"""
Core task runner functionality
"""

from enum import Enum
from typing import Callable, Dict, List, Optional, Any
from dataclasses import dataclass, field
from datetime import datetime


class TaskStatus(Enum):
    """Task execution status"""
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class Task:
    """
    Represents a task to be executed.
    
    Attributes:
        name: Task name
        func: Function to execute
        args: Positional arguments
        kwargs: Keyword arguments
        status: Current status
        result: Execution result
        error: Error message if failed
    """
    name: str
    func: Callable
    args: tuple = field(default_factory=tuple)
    kwargs: Dict = field(default_factory=dict)
    status: TaskStatus = TaskStatus.PENDING
    result: Any = None
    error: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)
    
    def run(self) -> Any:
        """
        Execute the task.
        
        Returns:
            Task result
            
        Raises:
            Exception: If task execution fails
        """
        self.status = TaskStatus.RUNNING
        try:
            self.result = self.func(*self.args, **self.kwargs)
            self.status = TaskStatus.SUCCESS
            return self.result
        except Exception as e:
            self.status = TaskStatus.FAILED
            self.error = str(e)
            raise


class TaskRunner:
    """
    Task runner that manages and executes tasks.
    
    Example:
        >>> runner = TaskRunner()
        >>> runner.add_task("greet", lambda: "Hello")
        >>> runner.run_all()
    """
    
    def __init__(self, max_workers: int = 4):
        """
        Initialize task runner.
        
        Args:
            max_workers: Maximum concurrent workers
        """
        self.max_workers = max_workers
        self.tasks: List[Task] = []
        self.results: Dict[str, Any] = {}
    
    def add_task(self, name: str, func: Callable, *args, **kwargs) -> Task:
        """
        Add a task to the runner.
        
        Args:
            name: Task name
            func: Function to execute
            *args: Positional arguments
            **kwargs: Keyword arguments
            
        Returns:
            Created task
        """
        task = Task(name=name, func=func, args=args, kwargs=kwargs)
        self.tasks.append(task)
        return task
    
    def run_all(self) -> Dict[str, Any]:
        """
        Run all pending tasks.
        
        Returns:
            Dictionary of task results
        """
        for task in self.tasks:
            if task.status == TaskStatus.PENDING:
                try:
                    result = task.run()
                    self.results[task.name] = result
                except Exception as e:
                    self.results[task.name] = None
        
        return self.results
    
    def get_task(self, name: str) -> Optional[Task]:
        """Get task by name."""
        for task in self.tasks:
            if task.name == name:
                return task
        return None
    
    def clear(self) -> None:
        """Clear all tasks."""
        self.tasks.clear()
        self.results.clear()

