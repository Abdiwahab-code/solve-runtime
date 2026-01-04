"""
SOLVE v1.0 - Complete Error Absorption Runtime
"""
from functools import wraps
from enum import Enum, auto

class State(Enum):
    """Runtime execution states"""
    RUNNING = auto()    # Normal execution
    STRESSED = auto()   # Recovered via correction/adaptation
    UNSAFE = auto()     # Using fallback

class SolveRuntime:
    """Complete SOLVE runtime engine"""
    
    def __init__(self, verbose=False):
        self.state = State.RUNNING
        self.verbose = verbose
        self.stats = {"total": 0, "success": 0, "recovered": 0, "fallback": 0}
    
    def execute(self, fn, *args, **kwargs):
        """Execute function with full SOLVE protection"""
        self.stats["total"] += 1
        func_name = fn.__name__
        
        if self.verbose:
            print(f"🔧 SOLVE executing: {func_name}{args}")
        
        try:
            # 1. Try normal execution
            result = fn(*args, **kwargs)
            self.state = State.RUNNING
            self.stats["success"] += 1
            
            if self.verbose:
                print(f"✅ {func_name}: Success")
            return result
            
        except Exception as e:
            if self.verbose:
                print(f"⚠️ {func_name} failed: {type(e).__name__}")
            
            # 2. Correction: Remove None values
            try:
                clean_args = [a for a in args if a is not None]
                clean_kwargs = {k: v for k, v in kwargs.items() if v is not None}
                
                if clean_args != list(args) or clean_kwargs != kwargs:
                    result = fn(*clean_args, **clean_kwargs)
                    self.state = State.STRESSED
                    self.stats["recovered"] += 1
                    
                    if self.verbose:
                        print(f"🔧 {func_name}: Corrected (removed None)")
                    return result
            except:
                pass
            
            # 3. Adaptation: Try simplified calls
            try:
                if args:
                    result = fn(args[0])
                    self.state = State.STRESSED
                    self.stats["recovered"] += 1
                    
                    if self.verbose:
                        print(f"🎯 {func_name}: Adapted (first arg only)")
                    return result
            except:
                pass
            
            # 4. Fallback: Guaranteed return
            self.state = State.UNSAFE
            self.stats["fallback"] += 1
            fallback_value = getattr(fn, "__solve_fallback__", None)
            
            if self.verbose:
                print(f"🛡️ {func_name}: Using fallback: {fallback_value}")
            
            return fallback_value
    
    def get_stats(self):
        """Get execution statistics"""
        return self.stats.copy()
    
    def reset_stats(self):
        """Reset statistics"""
        self.stats = {"total": 0, "success": 0, "recovered": 0, "fallback": 0}
    
    def get_state(self):
        """Get current state"""
        return self.state.name

# Global runtime instance
_global_runtime = SolveRuntime()

# ==================== DECORATORS ====================

def solve(verbose=False):
    """Main SOLVE decorator"""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            runtime = SolveRuntime(verbose=verbose) if verbose else _global_runtime
            return runtime.execute(fn, *args, **kwargs)
        return wrapper
    
    # Handle @solve without parentheses
    if callable(verbose):
        return decorator(verbose)
    return decorator

def fallback(value):
    """Set fallback value"""
    def decorator(fn):
        fn.__solve_fallback__ = value
        return fn
    return decorator

def invariant(check):
    """Add precondition check"""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not check(*args, **kwargs):
                raise RuntimeError(f"Invariant failed for {fn.__name__}")
            return fn(*args, **kwargs)
        return wrapper
    return decorator

def container(fn):
    """Simple error container"""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except Exception:
            return None
    return wrapper

# Convenience aliases
protect = solve
safe = solve
default = fallback

# Utility functions
def get_runtime_stats():
    """Get statistics from global runtime"""
    return _global_runtime.get_stats()

def reset_runtime_stats():
    """Reset global runtime statistics"""
    _global_runtime.reset_stats()

def get_runtime_state():
    """Get current runtime state"""
    return _global_runtime.get_state()
