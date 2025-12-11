"""
Task scheduling functionality
"""

from enum import Enum
from typing import Callable, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass


class ScheduleType(Enum):
    """Schedule type"""
    ONCE = "once"
    INTERVAL = "interval"
    DAILY = "daily"
    WEEKLY = "weekly"


@dataclass
class ScheduledTask:
    """A scheduled task"""
    name: str
    func: Callable
    schedule_type: ScheduleType
    interval: Optional[timedelta] = None
    next_run: Optional[datetime] = None
    last_run: Optional[datetime] = None


class Scheduler:
    """
    Task scheduler for periodic execution.
    
    Example:
        >>> scheduler = Scheduler()
        >>> scheduler.schedule("cleanup", cleanup_func, ScheduleType.DAILY)
    """
    
    def __init__(self):
        """Initialize scheduler."""
        self.scheduled_tasks: dict = {}
    
    def schedule(
        self,
        name: str,
        func: Callable,
        schedule_type: ScheduleType,
        interval: Optional[timedelta] = None
    ) -> ScheduledTask:
        """
        Schedule a task.
        
        Args:
            name: Task name
            func: Function to execute
            schedule_type: Type of schedule
            interval: Interval for INTERVAL type
            
        Returns:
            Scheduled task
        """
        task = ScheduledTask(
            name=name,
            func=func,
            schedule_type=schedule_type,
            interval=interval,
            next_run=datetime.now()
        )
        self.scheduled_tasks[name] = task
        return task
    
    def unschedule(self, name: str) -> bool:
        """Remove a scheduled task."""
        if name in self.scheduled_tasks:
            del self.scheduled_tasks[name]
            return True
        return False
    
    def get_pending(self) -> list:
        """Get tasks ready to run."""
        now = datetime.now()
        pending = []
        for task in self.scheduled_tasks.values():
            if task.next_run and task.next_run <= now:
                pending.append(task)
        return pending

