# SOLVE Runtime 🛡️

**Python runtime where errors are solved, not thrown.**

```python
from solve import solve, fallback

@solve
@fallback(0)
def divide(x, y):
    return x / y

print(divide(10, 2))  # 5.0
print(divide(10, 0))  # 0 (no crash!)
