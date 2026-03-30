"""
===========================================
BÀI TẬP MODULE 1: CƠ BẢN
===========================================
Làm các bài tập sau để củng cố kiến thức
"""

# ============================================
# BÀI TẬP 1: Variables & Types
# ============================================
"""
Tạo các biến sau:
- name: tên của bạn (string)
- age: tuổi (integer)
- height: chiều cao (float)
- is_student: boolean

In ra tất cả với format: "My name is X, I'm Y years old, Z meters tall"
Kiểm tra type của mỗi biến
"""

# Code của bạn ở đây:
def exercise_1():
    # TODO: Implement
    pass


# ============================================
# BÀI TẬP 2: String Manipulation
# ============================================
"""
Cho string: "  Hello, Python World!  "
1. Loại bỏ spaces ở 2 đầu
2. Chuyển thành lowercase
3. Đếm số lần xuất hiện của 'o'
4. Thay 'Python' bằng 'PHP'
5. Split thành list các từ
"""

def exercise_2():
    text = "  Hello, Python World!  "
    
    # TODO: Implement
    # stripped = ?
    # lowered = ?
    # count_o = ?
    # replaced = ?
    # words = ?
    pass


# ============================================
# BÀI TẬP 3: String Formatting
# ============================================
"""
Tạo một receipt đẹp như sau:
================================
        RECEIPT
================================
Item            Qty     Price
--------------------------------
Apple           5       $2.50
Banana          3       $1.80
Orange          7       $3.50
--------------------------------
Total:                  $7.80
================================

Dùng f-string và các format specifiers
"""

def exercise_3():
    items = [
        ("Apple", 5, 2.50),
        ("Banana", 3, 1.80),
        ("Orange", 7, 3.50)
    ]
    
    # TODO: Implement
    pass


# ============================================
# BÀI TẬP 4: Operators
# ============================================
"""
1. Cho 2 số a = 17, b = 5
   Tính và in: tổng, hiệu, tích, thương, phần dư, lũy thừa

2. Kiểm tra số chẵn lẻ dùng % và ternary operator

3. Cho danh sách languages = ["Python", "PHP", "JavaScript"]
   Kiểm tra "Python" có trong list không
   Kiểm tra "Java" có trong list không
"""

def exercise_4():
    a, b = 17, 5
    languages = ["Python", "PHP", "JavaScript"]
    
    # TODO: Implement
    pass


# ============================================
# BÀI TẬP 5: Palindrome Checker
# ============================================
"""
Viết hàm kiểm tra một string có phải palindrome không
(đọc xuôi ngược đều giống nhau)
Bỏ qua spaces và case

Ví dụ:
- "radar" -> True
- "A man a plan a canal Panama" -> True
- "hello" -> False
"""

def is_palindrome(text):
    # TODO: Implement
    pass


# ============================================
# BÀI TẬP 6: Email Validator (đơn giản)
# ============================================
"""
Viết hàm kiểm tra email đơn giản:
- Có chứa đúng 1 ký tự @
- Có ít nhất 1 ký tự trước @
- Có ít nhất 1 dấu . sau @
- Có ít nhất 2 ký tự sau dấu . cuối cùng

Ví dụ:
- "test@example.com" -> True
- "test.example.com" -> False
- "@example.com" -> False
"""

def is_valid_email(email):
    # TODO: Implement
    pass


# ============================================
# BÀI TẬP 7: Word Counter
# ============================================
"""
Đếm số từ trong một câu
Một từ được phân cách bởi space

Ví dụ:
- "Hello World" -> 2
- "  Python  is   awesome  " -> 3
"""

def count_words(sentence):
    # TODO: Implement
    pass


# ============================================
# BÀI TẬP 8: Temperature Converter
# ============================================
"""
Viết 2 hàm chuyển đổi nhiệt độ:
1. Celsius to Fahrenheit: F = C * 9/5 + 32
2. Fahrenheit to Celsius: C = (F - 32) * 5/9

In kết quả với 2 chữ số thập phân
"""

def celsius_to_fahrenheit(celsius):
    # TODO: Implement
    pass

def fahrenheit_to_celsius(fahrenheit):
    # TODO: Implement
    pass


# ============================================
# SOLUTIONS (Đáp án - xem sau khi đã thử làm!)
# ============================================

def solutions():
    print("="*50)
    print("SOLUTIONS")
    print("="*50)
    
    # Exercise 1
    print("\n--- Exercise 1 ---")
    name = "John"
    age = 25
    height = 1.75
    is_student = True
    print(f"My name is {name}, I'm {age} years old, {height} meters tall")
    print(f"Types: {type(name)}, {type(age)}, {type(height)}, {type(is_student)}")
    
    # Exercise 2
    print("\n--- Exercise 2 ---")
    text = "  Hello, Python World!  "
    stripped = text.strip()
    lowered = stripped.lower()
    count_o = lowered.count('o')
    replaced = stripped.replace('Python', 'PHP')
    words = stripped.split()
    print(f"Stripped: '{stripped}'")
    print(f"Lowered: '{lowered}'")
    print(f"Count 'o': {count_o}")
    print(f"Replaced: '{replaced}'")
    print(f"Words: {words}")
    
    # Exercise 3
    print("\n--- Exercise 3 ---")
    items = [
        ("Apple", 5, 2.50),
        ("Banana", 3, 1.80),
        ("Orange", 7, 3.50)
    ]
    
    print("=" * 32)
    print(f"{'RECEIPT':^32}")
    print("=" * 32)
    print(f"{'Item':<15} {'Qty':<8} {'Price':>7}")
    print("-" * 32)
    total = 0
    for name, qty, price in items:
        print(f"{name:<15} {qty:<8} ${price:>6.2f}")
        total += price
    print("-" * 32)
    print(f"{'Total:':<23} ${total:>6.2f}")
    print("=" * 32)
    
    # Exercise 4
    print("\n--- Exercise 4 ---")
    a, b = 17, 5
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    print(f"{a} / {b} = {a / b:.2f}")
    print(f"{a} % {b} = {a % b}")
    print(f"{a} ** {b} = {a ** b}")
    
    num = 10
    result = "even" if num % 2 == 0 else "odd"
    print(f"{num} is {result}")
    
    languages = ["Python", "PHP", "JavaScript"]
    print(f"Python in list: {'Python' in languages}")
    print(f"Java in list: {'Java' in languages}")
    
    # Exercise 5
    print("\n--- Exercise 5 ---")
    def is_palindrome(text):
        cleaned = text.lower().replace(" ", "")
        return cleaned == cleaned[::-1]
    
    print(f"'radar' is palindrome: {is_palindrome('radar')}")
    print(f"'A man a plan a canal Panama': {is_palindrome('A man a plan a canal Panama')}")
    print(f"'hello': {is_palindrome('hello')}")
    
    # Exercise 6
    print("\n--- Exercise 6 ---")
    def is_valid_email(email):
        if email.count('@') != 1:
            return False
        local, domain = email.split('@')
        if len(local) < 1:
            return False
        if '.' not in domain:
            return False
        parts = domain.split('.')
        if len(parts[-1]) < 2:
            return False
        return True
    
    print(f"test@example.com: {is_valid_email('test@example.com')}")
    print(f"test.example.com: {is_valid_email('test.example.com')}")
    print(f"@example.com: {is_valid_email('@example.com')}")
    
    # Exercise 7
    print("\n--- Exercise 7 ---")
    def count_words(sentence):
        return len(sentence.split())
    
    print(f"'Hello World': {count_words('Hello World')}")
    print(f"'  Python  is   awesome  ': {count_words('  Python  is   awesome  ')}")
    
    # Exercise 8
    print("\n--- Exercise 8 ---")
    def celsius_to_fahrenheit(c):
        return c * 9/5 + 32
    
    def fahrenheit_to_celsius(f):
        return (f - 32) * 5/9
    
    print(f"100°C = {celsius_to_fahrenheit(100):.2f}°F")
    print(f"32°F = {fahrenheit_to_celsius(32):.2f}°C")


if __name__ == "__main__":
    # Uncomment dòng dưới sau khi đã thử làm bài tập
    solutions()
