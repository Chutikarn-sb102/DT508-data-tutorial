import numpy as np

a = np.array([10, 20, 30, 40, 50])

# สถิติพ้ืนฐาน
print(a.mean()) # 30.0 (ค่าเฉลี่ย)
print(a.sum()) # 150 (ผลรวม)
print(a.max()) # 50 (ค่าสูงสุด)
print(a.min()) # 10 (ค่าต ่าสุด)
print(a.std()) # 14.14 (ส่วนเบี่ยงเบนฯ)

# คำนวณแบบ vectorized (เร็วมาก ไม่ต้องใช้loop)
b = a * 2# [20 40 60 80 100]
c = a + 5# [15 25 35 45 55]
d = np.sqrt(a) # รากที่สองของทุกค่า

# Indexing & Slicing
print(a[0]) # 10
print(a[1:4]) # [20 30 40]
print(a[a > 25]) # [30 40 50] ← Boolean indexing
