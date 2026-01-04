# solve.py - The complete runtime
def solve(fn):
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except Exception:
            return getattr(fn, "__solve_fallback__", None)
    return wrapper

def fallback(value):
    def decorator(fn):
        fn.__solve_fallback__ = value
        return fn
    return decorator

# That's it. 8 lines.
