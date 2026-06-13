import pandas as pd

# สร้างจาก Dictionary
data = {
"name": ["Golf", "Jam", "New", "Kim", "Kaow", "Jit"],
"age": [25, 30, 35, 28, 32, 26],
"job": ["Engineer", "Graphic Designer", "Doctor", "Teacher", "Chef", "Minister"],
"salary": [75000, 45000, 120000, 60000, 50000, 90000]
}
df = pd.DataFrame(data)

print(df)