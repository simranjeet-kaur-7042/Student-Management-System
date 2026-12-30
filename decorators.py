import time
from datetime import datetime
from functools import wraps

def log_operations(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        finally:
            try:
                with open("activity.log", "a") as file:
                    file.write(f"{datetime.now()} - {func.__name__}\n")
            except OSError:
                print("Unable to save log")
    return wrapper

def admin_required(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        if self.is_admin == False:
            print("Please login as admin first")
            return
        return func(self, *args, **kwargs)
    return wrapper

def limit_attempts(max_attempts):
    def decorator(func):
        attempts = 0
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            nonlocal attempts

            if self.is_admin:
                print("You are already logged in")
                return
            if attempts >= max_attempts:
                print("Maximum attempts reached")
                return
            attempts += 1
            return func(self, *args, **kwargs)
        return wrapper
    return decorator


def execution_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = func(*args, **kwargs)
        end = time.perf_counter()
        total_time = end - start
        print("Execution time:", round(total_time, 6), "seconds")
        return result
    return wrapper