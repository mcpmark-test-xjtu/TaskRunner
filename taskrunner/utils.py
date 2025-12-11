"""
Utility functions and decorators
"""

import time
import functools
from typing import Callable, Optional, Type


def retry(
    max_attempts: int = 3,
    delay: float = 1.0,
    exceptions: tuple = (Exception,)
) -> Callable:
    """
    Retry decorator for functions.
    
    Args:
        max_attempts: Maximum retry attempts
        delay: Delay between retries in seconds
        exceptions: Exceptions to catch
        
    Returns:
        Decorated function
        
    Example:
        >>> @retry(max_attempts=3)
        ... def unstable_func():
        ...     pass
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        time.sleep(delay)
            raise last_exception
        return wrapper
    return decorator


def timeout(seconds: float) -> Callable:
    """
    Timeout decorator (simplified version).
    
    Args:
        seconds: Timeout in seconds
        
    Returns:
        Decorated function
        
    Note:
        This is a simplified implementation.
        For production use, consider using signal or threading.
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Simplified: just record start time
            start = time.time()
            result = func(*args, **kwargs)
            elapsed = time.time() - start
            if elapsed > seconds:
                raise TimeoutError(f"Function exceeded {seconds}s timeout")
            return result
        return wrapper
    return decorator


def measure_time(func: Callable) -> Callable:
    """
    Measure execution time decorator.
    
    Args:
        func: Function to measure
        
    Returns:
        Decorated function with timing
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} took {elapsed:.3f}s")
        return result
    return wrapper

