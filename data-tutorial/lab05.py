import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("salary.csv")

# 1. Line Plot — แสดงแนวโน้มแนวราบ
months = ["ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค."]
sales = [120, 150, 130, 180, 200]
plt.rcParams["font.family"] = "Tahoma"
plt.figure(figsize=(8, 4))
plt.plot(months, sales, marker="o",
color="#d33941", linewidth=2)
plt.title("ยอดขายรายเดือน")
plt.xlabel("เดือน")
plt.ylabel("ยอดขาย (พัน)")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("line_plot.png", dpi=150)
plt.show()

# 2. Bar Plot — เปรียบเทียบข้อมูลแต่ละกลุ่ม
avg = df.groupby("job")["salary"].mean()
plt.rcParams["font.family"] = "Tahoma"
plt.bar(avg.index, avg.values, color="#58a6ff")
plt.xticks(rotation=45)
plt.title("เงินเดือนเฉลี่ยตามอาชีพ")
plt.tight_layout()
plt.show()