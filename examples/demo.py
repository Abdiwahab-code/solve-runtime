"""
Complete SOLVE demonstration
"""
from solve import solve, fallback, invariant, get_runtime_stats

print("=" * 60)
print("SOLVE v1.0 - Complete Demonstration")
print("=" * 60)

# Example 1: Financial calculation
@solve
@fallback(0.0)
@invariant(lambda principal, rate, time: all(x > 0 for x in (principal, rate, time)))
def calculate_interest(principal, rate, time):
    """Calculate compound interest safely"""
    return principal * (1 + rate/100) ** time

print("\n1. Financial Calculation:")
print(f"   Valid: ${calculate_interest(1000, 5, 10):.2f}")
print(f"   Invalid: ${calculate_interest(1000, -5, 10):.2f}")
print(f"   Missing: ${calculate_interest(None, 5, 10):.2f}")

# Example 2: Data processing pipeline
@solve(verbose=True)
@fallback({"status": "error", "data": []})
def process_data_pipeline(raw_data):
    """Process data with multiple potential failures"""
    if not raw_data:
        raise ValueError("No data provided")
    
    # Simulate processing steps
    cleaned = [x for x in raw_data if x is not None]
    transformed = [x * 2 for x in cleaned]
    analyzed = {"mean": sum(transformed)/len(transformed)}
    
    return {"status": "success", "data": analyzed}

print("\n2. Data Pipeline (with verbose output):")
print(f"   Good data: {process_data_pipeline([1, 2, 3, 4, 5])}")
print(f"   Bad data: {process_data_pipeline([1, None, 'text', 4])}")

# Example 3: API wrapper
class SafeAPI:
    @staticmethod
    @solve
    @fallback({"error": True})
    def request(endpoint, params=None):
        """Safe API request that never crashes"""
        # Simulate API call
        if endpoint == "/users" and params:
            return {"users": ["Alice", "Bob"], "count": 2}
        elif endpoint == "/data":
            raise ConnectionError("API timeout")
        else:
            raise ValueError("Invalid endpoint")

print("\n3. API Wrapper:")
api = SafeAPI()
print(f"   Valid request: {api.request('/users', {'page': 1})}")
print(f"   Failed request: {api.request('/data')}")
print(f"   Invalid request: {api.request('/invalid')}")

# Show runtime statistics
print("\n" + "=" * 60)
print("Runtime Statistics:")
stats = get_runtime_stats()
for key, value in stats.items():
    print(f"   {key}: {value}")

print("\n✅ All operations completed without crashes!")
print("=" * 60)
