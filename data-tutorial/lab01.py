import pandas as pd

# สร้างจาก list (index อัตโนมัติ0, 1, 2, ...)
s = pd.Series([10, 20, 30, 40])
print(s)
# 0 10
# 1 20
# 2 30
# 3 40

# สร้างพร้อมกำหนด index เอง (Label)
score = pd.Series(
[85, 92, 75, 95, 88,60],
index=["Golf", "Jam", "New",
"Kim", "Kaow", "Jit"]
)
print(score.mean())
print(score.max()) 
print(score.describe())