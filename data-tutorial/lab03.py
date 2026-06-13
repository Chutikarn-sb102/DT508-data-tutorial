# ติดตั้งแพ็กเกจ
# uv add gdown
import gdown
import pandas as pd

# วิธีที่ 1: ใช้URL ตรง (เปิ ดแชร์เป็นสาธารณะแล้ว)
url = "https://drive.google.com/file/d/1uAQitsTncbeSJq_bzedf9CjFaEnrzcyu/view"
gdown.download(url, "salary.csv")

# วิธีที่ 2: ใช้File ID โดยตรง (แนะน า)
file_id = "1uAQitsTncbeSJq_bzedf9CjFaEnrzcyu"
gdown.download(id=file_id, output="salary.csv")

# โหลดเข้า DataFrame
df = pd.read_csv("salary.csv")
print(df.head())