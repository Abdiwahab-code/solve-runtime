from solve import solve, fallback

@solve
@fallback("SAFE")
def divide(x, y):
    return x / y

print("SOLVE Test:")
print(f"10 / 2 = {divide(10, 2)}")
print(f"10 / 0 = {divide(10, 0)}")
print("✅ Works!")
