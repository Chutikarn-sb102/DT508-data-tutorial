import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

# 1. โหลดข้อมูล
df = pd.read_csv("salary.csv")
# 2. แปลงข้อมูลหมวดหมู่(Categorical) เป็นตัวเลข
le = LabelEncoder()
df["Job_encoded"] = le.fit_transform(df["Job"])

# กำหนด Feature (X) และ Target (y)
X = df[["Age", "Job_encoded"]]
y = df["Salary"]

# 3. แบ่งข้อมูลเป็นชุด Train และ Test (80:20)
X_train, X_test, y_train, y_test = train_test_split(
X, y, test_size=0.2, random_state=42
)

# 4. ปรับสเกลข้อมูล (Feature Scaling / Normalization)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 5. สร้างและฝึกสอนโมเดล (Model Training)
model = LinearRegression()
model.fit(X_train, y_train)

# 6. ทำนายผลและประเมินประสิทธิภาพ (Model Evaluation)
y_pred = model.predict(X_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)
print(f"RMSE: {rmse:,.0f} บาท")
print(f"R2 : {r2:.4f}")

# 7. ทำนายค่าข้อมูลใหม่ (Inference)
new_person = scaler.transform([[30, 2]]) # อายุ30, รหัสอาชีพ 2
predicted = model.predict(new_person)
print(f"เงินเดือนที่คาดการณ์: {predicted[0]:,.0f} บาท")

# 8. พล็อตกราฟเปรียบเทียบค่าจริง vs ค่าทำนาย
plt.rcParams["font.family"] = "Tahoma"
plt.scatter(y_test, y_pred, alpha=0.5)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--")
plt.xlabel("ค่าจริง (Actual)")
plt.ylabel("ค่าที่ทำนาย (Predicted)")
plt.show()