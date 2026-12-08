#!/usr/bin/env python3
import os
import sys
import urllib.parse

# บังคับให้รับและส่งข้อมูลเป็น UTF-8 (แก้ปัญหาภาษาไทยพังบน Windows)
sys.stdin.reconfigure(encoding='utf-8')
sys.stdout.reconfigure(encoding='utf-8')

# 1. พิมพ์ HTTP Header
print("Content-Type: text/html; charset=utf-8\n")

# 2. อ่านข้อมูลที่ส่งมาจาก Form
method = os.environ.get("REQUEST_METHOD", "GET")
if method == "POST":
    content_length = int(os.environ.get("CONTENT_LENGTH", 0))
    raw_data = sys.stdin.read(content_length)
else:
    raw_data = os.environ.get("QUERY_STRING", "")

params = urllib.parse.parse_qs(raw_data)

# 3. ดึงค่า x และ y มาคำนวณ
try:
    x = float(params.get("x", [0])[0])
    y = float(params.get("y", [0])[0])
    result = x + y
    
    x_disp = int(x) if x.is_integer() else x
    y_disp = int(y) if y.is_integer() else y
    res_disp = int(result) if result.is_integer() else result
    
    output_html = f"<h3>ผลลัพธ์ของ {x_disp} + {y_disp} = <span style='color: blue;'>{res_disp}</span></h3>"
except ValueError:
    output_html = "<h3 style='color: red;'>ข้อผิดพลาด: กรุณากรอกตัวเลขที่ถูกต้อง</h3>"

# 4. แสดงผลหน้า HTML
print(f"""<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <title>ผลลัพธ์การคำนวณ</title>
</head>
<body>
    <h2>ผลการคำนวณ</h2>
    {output_html}
    <br>
    <a href="/index.html">กลับไปหน้าคำนวณ</a>
</body>
</html>
""")