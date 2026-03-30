# Python + OpenAI API — Interview Prep (Cô đọng + Ví dụ)

Mục tiêu: đọc 1 file là đủ tự tin trả lời phỏng vấn cho phần **Python basics** và **OpenAI API basics**.

---

## 1) Python Basics

### 1.1 Comments
- Comment 1 dòng: `# ...`
- Docstring (nhiều dòng, mô tả hàm/class/module): `"""..."""`

```python
# comment 1 dòng

def add(a, b):
    """Return a + b."""
    return a + b
```

Câu hỏi phỏng vấn hay gặp:
- Khi nào dùng `#` vs docstring? (docstring để mô tả API của hàm/class; `#` để ghi chú logic)

---

### 1.2 Calculations (toán tử số học)
Toán tử cơ bản: `+ - * / // % **`

```python
a, b = 10, 3
print(a / b)   # 3.333... (luôn ra float)
print(a // b)  # 3 (floor division)
print(a % b)   # 1 (mod)
print(a ** b)  # 1000 (power)
```

Ghi nhớ nhanh:
- `//` là **floor**: với số âm có thể “nhỏ hơn” bạn tưởng.

```python
print(-7 // 3)  # -3
print(-7 % 3)   # 2 (cùng dấu với số chia)
```

Thứ tự ưu tiên hay hỏi:
- `()` → `**` → `* / // %` → `+ -` → so sánh (`< > == ...`) → `not` → `and` → `or`

---

### 1.3 Data types (int/float/str/bool)
- `int`: số nguyên
- `float`: số thực
- `str`: chuỗi
- `bool`: `True/False` (lưu ý: `bool` là subclass của `int`)

```python
print(type(42))
print(type(3.14))
print(type("hi"))
print(type(True))

print(True == 1)   # True
print(False == 0)  # True
```

Falsy values (rất hay hỏi):
- `0`, `0.0`, `""`, `[]`, `{}`, `()`, `None`, `False`

---

### 1.4 Variables
- Python là **dynamically typed** (không cần khai báo kiểu)
- Quy tắc tên biến: `snake_case`, không bắt đầu bằng số, tránh trùng keyword

```python
x = 10
x = "ten"  # hợp lệ

# gán nhiều biến
a, b, c = 1, 2, 3
```

---

### 1.5 Lists
Tính chất: có thứ tự, mutable, cho phép trùng.

Operations hay hỏi:
- Add: `append`, `insert`, `extend`
- Remove: `remove`, `pop`
- Sort: `sort` vs `sorted`
- Membership: `in`

```python
lst = ["a", "b"]

lst.append("c")
lst.insert(1, "x")
lst.extend(["d", "e"])

lst.remove("x")
last = lst.pop()  # trả về phần tử bị xóa

print(lst)
print(last)
```

Phân biệt nhanh:
- `append([3,4])` thêm **1 phần tử** là list
- `extend([3,4])` thêm **2 phần tử**

Copy list (hay bị hỏi để bắt lỗi reference):

```python
b = [1, 2]
a = b

a.append(3)
print(b)  # b cũng đổi

b = [1, 2]
a = b.copy()  # hoặc b[:]

a.append(3)
print(b)  # không đổi
```

List comprehension (rất quan trọng):

```python
evens = [x for x in range(10) if x % 2 == 0]
```

---

### 1.6 Dictionaries
Tính chất: key-value; từ Python 3.7+ giữ thứ tự insertion.

Hay hỏi:
- Truy cập: `d[key]` vs `d.get(key, default)`
- Duyệt: `keys()`, `values()`, `items()`

```python
d = {"name": "An", "age": 20}
print(d["name"])
print(d.get("salary", 0))

for k, v in d.items():
    print(k, v)
```

---

### 1.7 Sets
Tính chất: không thứ tự, không trùng lặp.

Lưu ý hay hỏi:
- `{}` là dict rỗng, set rỗng phải dùng `set()`

```python
s = set()
a = {1, 2, 2, 3}
print(a)  # {1,2,3}

b = {3, 4}
print(a | b)  # union
print(a & b)  # intersection
print(a - b)  # difference
```

---

### 1.8 Tuples
Tính chất: có thứ tự, immutable.

Bẫy hay hỏi:
- Tuple 1 phần tử cần dấu phẩy: `(1,)`

```python
t1 = (1)
t2 = (1,)
print(type(t1))
print(type(t2))

x, y = (10.5, 106.7)  # unpacking
```

---

### 1.9 Comparison operators
- `== != < > <= >=`
- Logic: `and`, `or`, `not`
- Chaining: `1 < x < 10`
- `is` vs `==`: identity vs equality

```python
x = 7
print(1 < x < 10)

a = [1, 2]
b = [1, 2]
print(a == b)  # True
print(a is b)  # False
```

---

### 1.10 Conditional statements

```python
score = 75

if score >= 90:
    level = "A"
elif score >= 70:
    level = "B"
else:
    level = "C"

# ternary
passed = "PASS" if score >= 50 else "FAIL"
```

---

### 1.11 For loops

```python
for i in range(3):
    print(i)

items = ["a", "b"]
for idx, item in enumerate(items):
    print(idx, item)

d = {"a": 1, "b": 2}
for k, v in d.items():
    print(k, v)
```

`break` / `continue`:

```python
for i in range(10):
    if i == 3:
        continue
    if i == 7:
        break
    print(i)
```

Loop `else` (phỏng vấn đôi khi hỏi):

```python
for x in [1, 3, 5]:
    if x % 2 == 0:
        print("found")
        break
else:
    print("no even")
```

---

### 1.12 While loops

```python
n = 3
while n > 0:
    print(n)
    n -= 1

# sentinel loop
while True:
    s = input("q để thoát: ")
    if s == "q":
        break
```

For vs While:
- `for`: duyệt iterable/biết trước số lần
- `while`: lặp đến khi điều kiện đạt

---

## 2) OpenAI API Basics (Python)

### 2.1 Models overview (nhìn nhanh)
- `gpt-4o-mini`: default cho đa số bài (nhanh/rẻ/cân bằng)
- `gpt-4o`: khi cần chất lượng cao hơn
- Reasoning models (ví dụ `o1`/`o1-mini`): bài logic/toán (tùy tình huống)

---

### 2.2 API authentication (an toàn)
Nguyên tắc: **không hardcode key** trong code, dùng biến môi trường hoặc `.env`.

```python
import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
```

Nếu đã set `OPENAI_API_KEY` trong môi trường:

```python
from openai import OpenAI
client = OpenAI()
```

---

### 2.3 Gửi request + đọc response

```python
from openai import OpenAI

client = OpenAI()

res = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "Bạn là trợ lý phỏng vấn Python, trả lời ngắn gọn."},
        {"role": "user", "content": "Phân biệt list và tuple."}
    ],
    temperature=0.2,
    max_tokens=200
)

text = res.choices[0].message.content
print(text)

# token usage
print(res.usage.total_tokens)
```

---

### 2.4 Chat roles
- `system`: định hình vai trò/format
- `user`: câu hỏi
- `assistant`: để lưu lịch sử multi-turn

---

### 2.5 Prompt design (cực quan trọng khi phỏng vấn)
Checklist prompt tốt:
- Rõ mục tiêu: “trả lời kiểu phỏng vấn”, “bullet”, “ngắn”, “có ví dụ”
- Ràng buộc output: JSON / code-only / 3 bullets
- Cho ví dụ (few-shot) nếu cần format ổn định

Ví dụ:

```python
system = "Bạn là Senior Python. Trả lời: 4 bullet, mỗi bullet <= 1 câu, có 1 ví dụ code." 
user = "Giải thích dict.get khác dict[key]."
```

---

### 2.6 Multi-turn conversation
API không tự nhớ, bạn phải gửi cả lịch sử.

```python
history = [{"role": "system", "content": "Bạn là trợ lý."}]

history.append({"role": "user", "content": "List comprehension là gì?"})
res = client.chat.completions.create(model="gpt-4o-mini", messages=history)
reply = res.choices[0].message.content
history.append({"role": "assistant", "content": reply})
```

---

### 2.7 Handling responses + errors
Lỗi thường gặp:
- `AuthenticationError`: sai key
- `RateLimitError`: vượt giới hạn
- `APIError`: lỗi server

```python
import time
from openai import AuthenticationError, RateLimitError, APIError

def ask_safe(client, prompt, retries=3):
    for attempt in range(retries):
        try:
            res = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
            )
            return res.choices[0].message.content
        except RateLimitError:
            time.sleep(2 ** attempt)
        except AuthenticationError:
            return "Sai API key"
        except APIError as e:
            return f"API error: {e}"

    return "Retry exhausted"
```

---

### 2.8 Real-world use cases (đủ để kể khi phỏng vấn)
- Tóm tắt văn bản
- Phân loại cảm xúc / trích xuất thông tin (format JSON)
- Chatbot hỗ trợ khách hàng

Ví dụ tóm tắt:

```python
def summarize(client, text):
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Tóm tắt trong 3 bullet."},
            {"role": "user", "content": text}
        ],
        temperature=0.2
    )
    return res.choices[0].message.content
```

---

## 3) Mini Q&A (luyện trả lời nhanh)

### Python
1) List vs Tuple?
- List: mutable; Tuple: immutable; tuple dùng cho dữ liệu cố định.

2) `is` vs `==`?
- `==` so sánh giá trị; `is` so sánh identity (cùng object).

3) `dict.get` vs `d[key]`?
- `d[key]` có thể KeyError; `get` trả default.

4) `append` vs `extend`?
- `append` thêm 1 phần tử; `extend` thêm nhiều phần tử.

### OpenAI API
1) Multi-turn làm sao?
- Lưu `messages` và gửi lại mỗi request.

2) Temperature để bao nhiêu cho code/Q&A?
- Thường thấp: `0.0`–`0.3`.

3) Kể 3 use cases?
- Tóm tắt, phân loại/trích xuất JSON, chatbot.
