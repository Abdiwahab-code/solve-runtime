"""
SOLVE - Error Absorption Runtime for Python
"""
from .solve import (
    solve, fallback, invariant, container,
    SolveRuntime, protect, safe, default,
    get_runtime_stats, reset_runtime_stats, get_runtime_state
)

__version__ = "1.0.0"
__all__ = [
    'solve', 'fallback', 'invariant', 'container',
    'SolveRuntime', 'protect', 'safe', 'default',
    'get_runtime_stats', 'reset_runtime_stats', 'get_runtime_state'
]
