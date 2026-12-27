"""Декораторы для журналирования и измерения вызовов."""
from functools import wraps
from logging import getLogger
from time import perf_counter
logger = getLogger("notes_cli")

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Вызов %s", func.__qualname__)
        return func(*args, **kwargs)
    return wrapper

def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        started = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            wrapper.last_duration = perf_counter() - started
    wrapper.last_duration = 0.0
    return wrapper
