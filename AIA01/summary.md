# 🐍 Python & OpenAI API — Tài Liệu Ôn Phỏng Vấn

> Cô đọng · Có ví dụ · Sẵn sàng phỏng vấn

---

## PHẦN 1 — PYTHON CƠ BẢN

---

### 1. Comments (Ghi chú)

```python
# Đây là comment một dòng

"""
Đây là comment
nhiều dòng (docstring)
"""

def tinh_tong(a, b):
    """Hàm trả về tổng của a và b."""
    return a + b
```

**Câu hỏi thường gặp:**
- *Khi nào dùng `#` vs `"""`?* → `#` cho ghi chú thông thường; `"""` cho docstring của hàm/class.

---

### 2. Calculations (Phép tính)

```python
a, b = 10, 3

print(a + b)   # 13  — cộng
print(a - b)   # 7   — trừ
print(a * b)   # 30  — nhân
print(a / b)   # 3.333... — chia (luôn trả float)
print(a // b)  # 3   — chia lấy phần nguyên
print(a % b)   # 1   — chia lấy dư (modulo)
print(a ** b)  # 1000 — lũy thừa
```

---

### 3. Data Types (Kiểu dữ liệu)

| Kiểu      | Ví dụ                   | Ghi chú                        |
|-----------|-------------------------|--------------------------------|
| `int`     | `x = 42`                | Số nguyên                      |
| `float`   | `x = 3.14`              | Số thực                        |
| `str`     | `x = "Hello"`           | Chuỗi ký tự                    |
| `bool`    | `x = True / False`      | Giá trị đúng/sai               |

```python
# Kiểm tra kiểu
print(type(42))       # <class 'int'>
print(type(3.14))     # <class 'float'>
print(type("hi"))     # <class 'str'>
print(type(True))     # <class 'bool'>

# Chuyển đổi kiểu (Type casting)
print(int("5"))       # 5
print(float(3))       # 3.0
print(str(100))       # "100"
print(bool(0))        # False  (0, "", [], None → False)
print(bool(1))        # True
```

**Lưu ý hay hỏi:** `bool` là subclass của `int` → `True == 1` và `False == 0`.

---

### 4. Variables (Biến)

```python
ten = "Dong"           # str
tuoi = 25              # int
chieu_cao = 1.72       # float
la_sinh_vien = False   # bool

# Python là dynamically typed — không cần khai báo kiểu
x = 10
x = "đổi thành string được luôn"

# Gán nhiều biến
a, b, c = 1, 2, 3
d = e = f = 0          # cùng giá trị

# Quy tắc đặt tên: snake_case, không bắt đầu bằng số
so_nguyen_to = 7       # ✅
# 7so = 7              # ❌
```

---

### 5. Strings (Chuỗi)

```python
s = "Xin chào Python"

# Các thao tác phổ biến
print(s.upper())          # "XIN CHÀO PYTHON"
print(s.lower())          # "xin chào python"
print(s.split())          # ['Xin', 'chào', 'Python']
print(s.replace("Python", "World"))
print(len(s))             # độ dài chuỗi
print(s[0])               # 'X' — indexing
print(s[0:3])             # 'Xin' — slicing

# f-string (cách được dùng nhất hiện nay)
ten = "Dong"
tuoi = 25
print(f"Tên: {ten}, Tuổi: {tuoi}")   # "Tên: Dong, Tuổi: 25"
print(f"2 + 2 = {2 + 2}")            # "2 + 2 = 4"
```

---

### 6. Lists (Danh sách)

> Có thứ tự · Có thể thay đổi · Cho phép trùng · Dùng `[]`

```python
fruits = ["táo", "cam", "chuối"]

# Truy cập
print(fruits[0])       # "táo"
print(fruits[-1])      # "chuối" (index âm = đếm từ cuối)

# Thêm / Xoá
fruits.append("xoài")          # thêm vào cuối
fruits.insert(1, "dứa")        # chèn vào vị trí 1
fruits.remove("cam")           # xoá theo giá trị
popped = fruits.pop()          # xoá và trả về phần tử cuối
fruits.pop(0)                  # xoá theo index

# Thông tin
print(len(fruits))             # số lượng phần tử
print("táo" in fruits)         # True/False — kiểm tra tồn tại

# Duyệt list
for fruit in fruits:
    print(fruit)

# List comprehension (quan trọng!)
binh_phuong = [x**2 for x in range(5)]   # [0, 1, 4, 9, 16]
chan = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# Sắp xếp
fruits.sort()                  # sắp xếp tại chỗ
sorted_fruits = sorted(fruits) # trả list mới
```

---

### 7. Dictionaries (Từ điển)

> Cặp key-value · Có thứ tự (Python 3.7+) · Key phải unique · Dùng `{}`

```python
nguoi = {
    "ten": "Dong",
    "tuoi": 25,
    "nghe_nghiep": "Tester"
}

# Truy cập
print(nguoi["ten"])                    # "Dong"
print(nguoi.get("luong", 0))          # 0 — an toàn hơn, không raise lỗi

# Thêm / Sửa / Xoá
nguoi["email"] = "dong@example.com"   # thêm key mới
nguoi["tuoi"] = 26                     # sửa giá trị
del nguoi["nghe_nghiep"]              # xoá key
popped = nguoi.pop("email")           # xoá và lấy giá trị

# Duyệt
for key in nguoi:
    print(key, nguoi[key])

for key, value in nguoi.items():
    print(f"{key}: {value}")

# Kiểm tra
print("ten" in nguoi)      # True
print(nguoi.keys())        # dict_keys(['ten', 'tuoi'])
print(nguoi.values())      # dict_values(['Dong', 26])
```

---

### 8. Sets (Tập hợp)

> Không thứ tự · Không trùng lặp · Dùng `{}`

```python
a = {1, 2, 3, 3, 2}
print(a)    # {1, 2, 3} — tự loại trùng

b = {3, 4, 5}

# Phép toán tập hợp
print(a | b)   # {1, 2, 3, 4, 5} — hợp (union)
print(a & b)   # {3}              — giao (intersection)
print(a - b)   # {1, 2}          — hiệu (difference)

# Thêm / Xoá
a.add(10)
a.discard(1)    # không lỗi nếu không có

# Dùng khi nào?
# → Loại trùng lặp nhanh: list(set([1,2,2,3])) → [1, 2, 3]
# → Kiểm tra phần tử: 3 in a (nhanh hơn list)
```

---

### 9. Tuples (Bộ giá trị)

> Có thứ tự · **Không thể thay đổi** (immutable) · Dùng `()`

```python
toa_do = (10.5, 106.7)
mau_sac = ("do", "xanh", "vang")

# Truy cập như list
print(toa_do[0])    # 10.5
print(mau_sac[-1])  # "vang"

# Không thể sửa
# toa_do[0] = 0    # ❌ TypeError

# Unpacking (rất hay dùng)
x, y = toa_do
print(x, y)   # 10.5 106.7

# Dùng tuple khi dữ liệu không nên thay đổi
# Ví dụ: RGB color, tọa độ, ngày sinh
```

**So sánh nhanh:**

| | List | Tuple | Set | Dict |
|--|------|-------|-----|------|
| Thứ tự | ✅ | ✅ | ❌ | ✅ |
| Trùng lặp | ✅ | ✅ | ❌ | Key: ❌ |
| Sửa được | ✅ | ❌ | ✅ | ✅ |

---

### 10. Comparison Operators (Toán tử so sánh)

```python
x, y = 5, 10

print(x == y)   # False — bằng
print(x != y)   # True  — khác
print(x < y)    # True  — nhỏ hơn
print(x > y)    # False — lớn hơn
print(x <= y)   # True  — nhỏ hơn hoặc bằng
print(x >= y)   # False — lớn hơn hoặc bằng

# Toán tử logic
print(x > 0 and y > 0)   # True  — cả hai đều đúng
print(x > 10 or y > 5)   # True  — ít nhất một đúng
print(not (x == y))       # True  — phủ định

# is vs == (quan trọng!)
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)   # True  — so sánh GIÁ TRỊ
print(a is b)   # False — so sánh ĐỊA CHỈ BỘ NHỚ

c = a
print(a is c)   # True  — cùng một object
```

---

### 11. Conditional Statements (Câu lệnh điều kiện)

```python
diem = 75

if diem >= 90:
    print("Xuất sắc")
elif diem >= 70:
    print("Khá")       # ← in ra cái này
elif diem >= 50:
    print("Trung bình")
else:
    print("Yếu")

# Ternary (một dòng)
ket_qua = "Đậu" if diem >= 50 else "Rớt"
print(ket_qua)    # "Đậu"

# Falsy values: 0, "", [], {}, None, False
if not []:
    print("List rỗng là falsy")  # ← in ra
```

---

### 12. For Loops

```python
# Duyệt list
fruits = ["táo", "cam", "chuối"]
for fruit in fruits:
    print(fruit)

# range()
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):       # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):   # 0, 2, 4, 6, 8
    print(i)

# enumerate() — lấy cả index lẫn giá trị
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# Duyệt dict
info = {"ten": "Dong", "tuoi": 25}
for key, value in info.items():
    print(f"{key} = {value}")

# break và continue
for i in range(10):
    if i == 3:
        continue    # bỏ qua i=3, tiếp tục
    if i == 7:
        break       # dừng hoàn toàn
    print(i)        # 0, 1, 2, 4, 5, 6
```

---

### 13. While Loops

```python
# Cơ bản
dem = 0
while dem < 5:
    print(dem)
    dem += 1      # QUAN TRỌNG: phải tăng để tránh vòng lặp vô hạn

# Vòng lặp với điều kiện break
while True:
    nhap = input("Nhập 'quit' để thoát: ")
    if nhap == "quit":
        break
    print(f"Bạn nhập: {nhap}")

# while + else (ít phổ biến nhưng có thể hỏi)
n = 5
while n > 0:
    n -= 1
else:
    print("Vòng lặp kết thúc tự nhiên")  # Chạy khi while kết thúc (không phải do break)
```

**Khi nào dùng for vs while?**
- `for` → biết trước số lần lặp / duyệt collection
- `while` → lặp đến khi thỏa điều kiện nào đó

---

## PHẦN 2 — OPENAI API

---

### 14. OpenAI Models Overview

| Model | Mô tả | Dùng khi |
|-------|--------|----------|
| `gpt-4o` | Mạnh nhất, đa phương thức (text + image) | Cần chất lượng cao |
| `gpt-4o-mini` | Nhỏ hơn, rẻ hơn, vẫn thông minh | Cần cân bằng chi phí/chất lượng |
| `gpt-4-turbo` | GPT-4 tốc độ cao | Tác vụ phức tạp |
| `gpt-3.5-turbo` | Nhanh, rẻ | Tác vụ đơn giản |
| `o1`, `o1-mini` | Reasoning models, tư duy sâu | Bài toán logic, toán học |

---

### 15. API Authentication (Xác thực)

```python
from openai import OpenAI

# Cách 1: Truyền trực tiếp (KHÔNG nên dùng cho production)
client = OpenAI(api_key="sk-...")

# Cách 2: Dùng biến môi trường (KHUYẾN NGHỊ)
import os
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# Cách 3: Tự động đọc từ OPENAI_API_KEY (nếu đã set env var)
client = OpenAI()  # đọc OPENAI_API_KEY tự động
```

```bash
# Set biến môi trường trên terminal
export OPENAI_API_KEY="sk-..."     # Linux/Mac
set OPENAI_API_KEY=sk-...          # Windows CMD
```

**Lưu ý bảo mật:** Không commit API key lên Git. Dùng `.env` + `python-dotenv`.

```python
# Cài: pip install python-dotenv
from dotenv import load_dotenv
load_dotenv()   # đọc file .env

client = OpenAI()  # lấy key từ .env
```

---

### 16. Sending Requests & Handling Responses

```python
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "Bạn là trợ lý hữu ích."},
        {"role": "user", "content": "Python là gì?"}
    ],
    temperature=0.7,     # 0 = ổn định, 1 = sáng tạo
    max_tokens=500       # giới hạn độ dài phản hồi
)

# Lấy nội dung phản hồi
text = response.choices[0].message.content
print(text)

# Thông tin thêm
print(response.model)                      # model đã dùng
print(response.usage.total_tokens)         # tổng token đã dùng
print(response.usage.prompt_tokens)        # token của input
print(response.usage.completion_tokens)    # token của output
```

---

### 17. Chat Completions — Roles

```python
messages = [
    # system: định hình tính cách/vai trò của AI
    {"role": "system", "content": "Bạn là chuyên gia Python, trả lời ngắn gọn bằng tiếng Việt."},

    # user: tin nhắn của người dùng
    {"role": "user", "content": "List là gì?"},

    # assistant: phản hồi của AI (dùng để giữ lịch sử hội thoại)
    {"role": "assistant", "content": "List là kiểu dữ liệu có thứ tự, có thể sửa được."},

    # user tiếp theo
    {"role": "user", "content": "Tuple khác List thế nào?"}
]
```

---

### 18. Text Generation & Prompt Design

```python
# Cơ bản
def hoi_ai(cau_hoi):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": cau_hoi}]
    )
    return response.choices[0].message.content

# Kỹ thuật viết prompt tốt

# 1. Rõ ràng và cụ thể
prompt_tot = "Giải thích khái niệm 'list comprehension' trong Python bằng 3 ví dụ ngắn."
prompt_xau = "Nói về Python."  # ❌ quá mơ hồ

# 2. Dùng System prompt để định vai trò
system = "Bạn là giáo viên Python dạy cho người mới học. Dùng ngôn ngữ đơn giản, ví dụ thực tế."

# 3. Few-shot prompting — cho ví dụ mẫu
prompt_few_shot = """
Phân loại cảm xúc của câu sau (Tích cực / Tiêu cực / Trung tính):

Câu: "Hôm nay trời đẹp quá!" → Tích cực
Câu: "Tôi bị trễ xe buýt." → Tiêu cực
Câu: "Tôi đang đọc sách." → Trung tính
Câu: "Code chạy ngon, thích ghê!"
"""

# 4. Chain-of-thought — yêu cầu suy nghĩ từng bước
cot_prompt = "Hãy giải bài toán sau, suy nghĩ từng bước: ..."
```

---

### 19. Multi-turn Conversation (Hội thoại nhiều lượt)

```python
from openai import OpenAI

client = OpenAI()

def chatbot():
    lich_su = [
        {"role": "system", "content": "Bạn là trợ lý Python thân thiện."}
    ]

    print("Chatbot Python (gõ 'quit' để thoát)")

    while True:
        user_input = input("Bạn: ")
        if user_input.lower() == "quit":
            break

        # Thêm tin nhắn user vào lịch sử
        lich_su.append({"role": "user", "content": user_input})

        # Gửi toàn bộ lịch sử
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=lich_su
        )

        ai_reply = response.choices[0].message.content

        # Thêm phản hồi của AI vào lịch sử
        lich_su.append({"role": "assistant", "content": ai_reply})

        print(f"AI: {ai_reply}\n")

chatbot()
```

---

### 20. Handling Errors (Xử lý lỗi)

```python
from openai import OpenAI, APIError, RateLimitError, AuthenticationError
import time

client = OpenAI()

def goi_api_an_toan(cau_hoi, so_lan_thu=3):
    for attempt in range(so_lan_thu):
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": cau_hoi}]
            )
            return response.choices[0].message.content

        except AuthenticationError:
            print("❌ API key không hợp lệ!")
            return None

        except RateLimitError:
            wait = 2 ** attempt  # exponential backoff: 1s, 2s, 4s
            print(f"⚠️ Quá giới hạn! Chờ {wait}s...")
            time.sleep(wait)

        except APIError as e:
            print(f"❌ Lỗi API: {e}")
            return None

    return None
```

---

### 21. Real-world Use Cases

#### Tóm tắt văn bản
```python
def tom_tat(van_ban, so_tu=100):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": f"Tóm tắt văn bản sau trong {so_tu} từ."},
            {"role": "user", "content": van_ban}
        ]
    )
    return response.choices[0].message.content
```

#### Phân loại / Phân tích cảm xúc
```python
def phan_tich_cam_xuc(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"Phân tích cảm xúc của câu sau, trả về JSON {{\"cam_xuc\": \"...\", \"diem_so\": 0-10}}:\n{text}"
        }],
        response_format={"type": "json_object"}  # ép trả JSON
    )
    import json
    return json.loads(response.choices[0].message.content)
```

#### Sinh code tự động
```python
def sinh_code(mo_ta):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "Bạn là lập trình viên Python. Chỉ trả về code, không giải thích."},
            {"role": "user", "content": f"Viết hàm Python: {mo_ta}"}
        ]
    )
    return response.choices[0].message.content
```

#### Chatbot khách hàng
```python
def chatbot_cskh(san_pham_info):
    system_prompt = f"""Bạn là nhân viên CSKH của cửa hàng.
    Thông tin sản phẩm: {san_pham_info}
    Hãy trả lời lịch sự, ngắn gọn, bằng tiếng Việt."""

    lich_su = [{"role": "system", "content": system_prompt}]
    # ... multi-turn như ví dụ trên
```

---

## TỔNG KẾT — Checklist Phỏng Vấn ✅

### Python
- [ ] Phân biệt được `int`, `float`, `str`, `bool`
- [ ] Biết khi nào dùng `list` vs `tuple` vs `set` vs `dict`
- [ ] Viết được `for` loop và `while` loop
- [ ] Dùng được `if/elif/else`
- [ ] Giải thích `is` vs `==`
- [ ] Viết được list comprehension
- [ ] Dùng được f-string
- [ ] Biết các method phổ biến: `.append()`, `.get()`, `.items()`, `.split()`, v.v.

### OpenAI API
- [ ] Biết các model chính và khi nào dùng model nào
- [ ] Set up API key an toàn (env var / dotenv)
- [ ] Hiểu 3 roles: `system`, `user`, `assistant`
- [ ] Gửi request và lấy nội dung từ response
- [ ] Xây dựng được multi-turn conversation
- [ ] Xử lý lỗi cơ bản (`try/except`)
- [ ] Nêu được ít nhất 3 use case thực tế

---

*Chúc bạn phỏng vấn thành công! 🚀*