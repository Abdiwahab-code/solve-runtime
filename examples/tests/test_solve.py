"""
Comprehensive test suite for SOLVE
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from solve import solve, fallback, invariant, SolveRuntime

def test_basic_error_absorption():
    """Test that errors are absorbed"""
    @solve
    @fallback("ERROR")
    def risky(x, y):
        return x / y
    
    assert risky(10, 2) == 5.0
    assert risky(10, 0) == "ERROR"
    assert risky("ten", 2) == "ERROR"

def test_correction_pipeline():
    """Test correction (None removal)"""
    call_log = []
    
    @solve
    @fallback("FAILED")
    def log_calls(a, b, c=None):
        call_log.append((a, b, c))
        if c is None:
            raise ValueError("c required")
        return f"{a}-{b}-{c}"
    
    # This should trigger correction (remove None)
    result = log_calls(1, 2, None)
    assert len(call_log) >= 1
    assert result != "FAILED"  # Should succeed after correction

def test_invariant_enforcement():
    """Test invariant checking"""
    @solve
    @invariant(lambda x: x > 0)
    @fallback(-1)
    def sqrt_positive(x):
        return x ** 0.5
    
    assert sqrt_positive(16) == 4.0
    assert sqrt_positive(-4) == -1  # Invariant fails → fallback

def test_runtime_statistics():
    """Test statistics tracking"""
    runtime = SolveRuntime(verbose=False)
    
    @solve
    @fallback(0)
    def test_func(x):
        if x < 0:
            raise ValueError("Negative")
        return x * 2
    
    runtime.execute(test_func, 5)   # Success
    runtime.execute(test_func, -5)  # Fallback
    
    stats = runtime.get_stats()
    assert stats["total"] == 2
    assert stats["success"] == 1
    assert stats["fallback"] == 1

def test_verbose_output():
    """Test verbose mode"""
    import io
    from contextlib import redirect_stdout
    
    @solve(verbose=True)
    @fallback("QUIET")
    def noisy_func(x):
        return x / 0
    
    f = io.StringIO()
    with redirect_stdout(f):
        result = noisy_func(10)
    
    output = f.getvalue()
    assert "SOLVE" in output
    assert result == "QUIET"

def test_state_transitions():
    """Test runtime state changes"""
    runtime = SolveRuntime()
    
    @solve
    @fallback("FALLBACK")
    def state_test(x):
        if x == "error":
            raise RuntimeError("Test error")
        return "OK"
    
    # Normal execution
    runtime.execute(state_test, "ok")
    assert runtime.get_state() == "RUNNING"
    
    # Error with fallback
    runtime.execute(state_test, "error")
    assert runtime.get_state() == "UNSAFE"

def run_all_tests():
    """Run all tests"""
    print("🧪 Running SOLVE test suite...")
    
    tests = [
        test_basic_error_absorption,
        test_correction_pipeline,
        test_invariant_enforcement,
        test_runtime_statistics,
        test_verbose_output,
        test_state_transitions,
    ]
    
    passed = 0
    for test in tests:
        try:
            test()
            print(f"✅ {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"❌ {test.__name__}: {e}")
        except Exception as e:
            print(f"⚠️ {test.__name__}: Unexpected error - {e}")
    
    print(f"\n📊 Results: {passed}/{len(tests)} tests passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! SOLVE is production-ready.")
        return True
    else:
        print("🔧 Some tests failed. Needs debugging.")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
