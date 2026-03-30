"""
===========================================
BÀI 1: CÚ PHÁP CƠ BẢN PYTHON
===========================================
So sánh: PHP cần dấu $ cho biến, ; cuối dòng, {} cho blocks
Python: Không cần những thứ đó, dùng indentation (thụt đầu dòng)
"""

# ============================================
# 1. COMMENTS
# ============================================

# Đây là comment 1 dòng (giống // trong PHP)

"""
Đây là comment nhiều dòng
hoặc docstring
(giống /* */ trong PHP)
"""

# ============================================
# 2. BIẾN VÀ KIỂU DỮ LIỆU
# ============================================

# PHP: $name = "John";
# Python: Không cần $, không cần ;
name = "John"
age = 30
height = 1.75
is_developer = True  # PHP dùng true (lowercase)

# Kiểm tra kiểu dữ liệu
print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(height))     # <class 'float'>
print(type(is_developer))  # <class 'bool'>

# ============================================
# 3. KIỂU DỮ LIỆU CƠ BẢN
# ============================================

# String
greeting = "Hello, World!"
greeting2 = 'Hello, World!'  # Single hoặc double quotes đều OK

# Integer
number = 42
negative = -10
binary = 0b1010      # Binary: 10
hexadecimal = 0xFF   # Hex: 255

# Float
pi = 3.14159
scientific = 1.5e10  # 1.5 x 10^10

# Boolean
is_active = True
is_deleted = False

# None (tương đương null trong PHP)
empty_value = None

# ============================================
# 4. KHAI BÁO NHIỀU BIẾN
# ============================================

# Cách 1: Trên nhiều dòng
a = 1
b = 2
c = 3

# Cách 2: Trên 1 dòng (Python cho phép)
x, y, z = 1, 2, 3

# Cách 3: Cùng giá trị
i = j = k = 0

# Swap giá trị (rất cool, PHP không có!)
a, b = b, a  # Hoán đổi giá trị a và b

# ============================================
# 5. PRINT & OUTPUT
# ============================================

# PHP: echo "Hello"; hoặc print "Hello";
# Python: print() là hàm

print("Hello, World!")

# In nhiều giá trị
print("Name:", name, "Age:", age)

# Thay đổi separator
print("a", "b", "c", sep="-")  # Output: a-b-c

# Thay đổi end character (mặc định là \n)
print("Hello", end=" ")
print("World")  # Output: Hello World

# ============================================
# 6. STRING FORMATTING
# ============================================

name = "Python"
version = 3.12

# Cách 1: f-string (Python 3.6+) - KHUYÊN DÙNG
# Tương tự PHP: "Hello $name" hoặc "Hello {$name}"
message = f"Hello, {name}! Version {version}"
print(message)

# Cách 2: format() method
message = "Hello, {}! Version {}".format(name, version)
print(message)

# Cách 3: format() với tên
message = "Hello, {lang}! Version {ver}".format(lang=name, ver=version)
print(message)

# Cách 4: % operator (cũ, ít dùng)
message = "Hello, %s! Version %.2f" % (name, version)
print(message)

# F-string với expressions
a = 10
b = 5
print(f"{a} + {b} = {a + b}")  # 10 + 5 = 15

# F-string formatting
price = 1234.5678
print(f"Price: {price:.2f}")  # Price: 1234.57
print(f"Price: {price:,.2f}")  # Price: 1,234.57

# ============================================
# 7. INPUT TỪ USER
# ============================================

# PHP: $input = readline("Enter name: ");
# Python:
# user_input = input("Enter your name: ")
# print(f"Hello, {user_input}!")

# Lưu ý: input() luôn trả về string
# age = input("Enter age: ")  # "25" - string
# age = int(input("Enter age: "))  # 25 - integer

# ============================================
# 8. TYPE CONVERSION
# ============================================

# String to int
num_str = "42"
num_int = int(num_str)

# String to float
price_str = "19.99"
price_float = float(price_str)

# Number to string
age = 30
age_str = str(age)

# Check if string is numeric
print("42".isdigit())  # True
print("42.5".isdigit())  # False (vì có dấu .)

# ============================================
# 9. CONSTANTS
# ============================================

# PHP: define('PI', 3.14) hoặc const PI = 3.14
# Python: Không có constant thực sự, dùng UPPERCASE convention

PI = 3.14159
MAX_SIZE = 100
API_KEY = "secret_key"

# Python sẽ không ngăn bạn thay đổi, nhưng convention là không đổi

# ============================================
# 10. INDENTATION (QUAN TRỌNG!)
# ============================================

# Python dùng indentation thay vì {} để định nghĩa blocks
# Thường dùng 4 spaces (hoặc 1 tab, nhưng 4 spaces phổ biến hơn)

if True:
    print("This is inside if block")
    print("Still inside")
print("This is outside")

# Lỗi phổ biến: Indentation không đúng
# if True:
# print("Error!")  # IndentationError!


# ============================================
# CHẠY THỬ
# ============================================
if __name__ == "__main__":
    print("\n" + "="*50)
    print("DEMO: Cú pháp cơ bản Python")
    print("="*50)
    
    # Variables
    language = "Python"
    year = 2024
    
    print(f"\nLearning {language} in {year}")
    print(f"Type of language: {type(language)}")
    print(f"Type of year: {type(year)}")
    
    # Multiple assignment
    a, b, c = 1, 2, 3
    print(f"\na={a}, b={b}, c={c}")
    
    # Swap
    a, b = b, a
    print(f"After swap: a={a}, b={b}")
    
    # F-string formatting
    price = 1234567.89
    print(f"\nFormatted price: ${price:,.2f}")
