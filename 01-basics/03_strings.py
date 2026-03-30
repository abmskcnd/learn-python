"""
===========================================
BÀI 3: STRINGS (CHUỖI)
===========================================
String trong Python rất mạnh và có nhiều methods hữu ích
"""

# ============================================
# 1. KHAI BÁO STRING
# ============================================

# Single quotes
s1 = 'Hello, World!'

# Double quotes (giống nhau, không như PHP)
s2 = "Hello, World!"

# Multi-line string (triple quotes)
s3 = """This is a
multi-line
string"""

s4 = '''This also works
for multi-line'''

# Raw string (ignore escape characters)
# Hữu ích cho regex, file paths
path = r"C:\Users\name\folder"  # Không cần escape \
print(path)  # C:\Users\name\folder

# ============================================
# 2. STRING ESCAPE CHARACTERS
# ============================================

# Giống PHP
print("Hello\nWorld")     # New line
print("Hello\tWorld")     # Tab
print("Hello\\World")     # Backslash
print("Hello \"World\"")  # Double quote
print('Hello \'World\'')  # Single quote

# ============================================
# 3. STRING INDEXING & SLICING
# ============================================

text = "Python"

# Indexing (0-based)
print(text[0])    # P (ký tự đầu)
print(text[1])    # y
print(text[-1])   # n (ký tự cuối)
print(text[-2])   # o (ký tự áp cuối)

# Slicing: string[start:end:step]
# PHP: substr($text, start, length)
# Python: text[start:end] (end không bao gồm)

print(text[0:3])   # Pyt (index 0, 1, 2)
print(text[:3])    # Pyt (từ đầu đến index 2)
print(text[3:])    # hon (từ index 3 đến hết)
print(text[::2])   # Pto (step = 2, lấy cách 1)
print(text[::-1])  # nohtyP (đảo ngược string!)

# ============================================
# 4. STRING METHODS
# ============================================

text = "  Hello, World!  "

# Thay đổi case
print("UPPERCASE:".lower())        # lowercase
print("lowercase".upper())         # UPPERCASE
print("hello world".title())       # Hello World
print("hello world".capitalize())  # Hello world
print("HeLLo".swapcase())          # hEllO

# Strip whitespace (PHP: trim)
print(text.strip())    # "Hello, World!" (trim both)
print(text.lstrip())   # "Hello, World!  " (trim left)
print(text.rstrip())   # "  Hello, World!" (trim right)

# Find & Replace
text = "Hello, World!"
print(text.find("World"))      # 7 (index), -1 nếu không tìm thấy
print(text.index("World"))     # 7, raise exception nếu không tìm thấy
print(text.replace("World", "Python"))  # Hello, Python!

# Count
print("banana".count("a"))  # 3

# Check methods
print("hello".isalpha())     # True (chỉ chữ cái)
print("12345".isdigit())     # True (chỉ số)
print("hello123".isalnum())  # True (chữ và số)
print("   ".isspace())       # True (chỉ whitespace)
print("Hello".startswith("He"))  # True
print("Hello".endswith("lo"))    # True

# ============================================
# 5. STRING SPLIT & JOIN
# ============================================

# Split - tách string thành list
# PHP: explode(",", $string)
# Python: string.split(",")

text = "apple,banana,cherry"
fruits = text.split(",")
print(fruits)  # ['apple', 'banana', 'cherry']

# Split với limit
text = "a,b,c,d,e"
print(text.split(",", 2))  # ['a', 'b', 'c,d,e']

# Split by whitespace (default)
text = "Hello World Python"
print(text.split())  # ['Hello', 'World', 'Python']

# Join - nối list thành string
# PHP: implode(",", $array)
# Python: ",".join(list)

words = ["Hello", "World", "Python"]
result = " ".join(words)
print(result)  # "Hello World Python"

result = "-".join(words)
print(result)  # "Hello-World-Python"

# ============================================
# 6. STRING FORMATTING (Chi tiết)
# ============================================

name = "John"
age = 30
height = 1.756

# F-string (Python 3.6+) - KHUYÊN DÙNG
print(f"Name: {name}, Age: {age}")

# Format specifiers
print(f"Height: {height:.2f}")      # 1.76 (2 decimal places)
print(f"Age: {age:05d}")            # 00030 (pad with zeros)
print(f"Name: {name:>10}")          # "      John" (right align, width 10)
print(f"Name: {name:<10}")          # "John      " (left align)
print(f"Name: {name:^10}")          # "   John   " (center)

# Number formatting
number = 1234567.89
print(f"Number: {number:,.2f}")     # 1,234,567.89
print(f"Percent: {0.756:.1%}")      # 75.6%

# Binary, Octal, Hex
n = 255
print(f"Binary: {n:b}")    # 11111111
print(f"Octal: {n:o}")     # 377
print(f"Hex: {n:x}")       # ff
print(f"Hex: {n:X}")       # FF

# ============================================
# 7. STRING CONCATENATION
# ============================================

# Cách 1: + operator
s1 = "Hello"
s2 = "World"
result = s1 + " " + s2
print(result)  # Hello World

# Cách 2: join (hiệu quả hơn cho nhiều strings)
parts = ["Hello", "World", "Python"]
result = " ".join(parts)

# Cách 3: f-string
result = f"{s1} {s2}"

# Repeat string
print("=" * 50)  # 50 dấu =
print("Ha" * 3)  # HaHaHa

# ============================================
# 8. STRING IMMUTABILITY
# ============================================

# String trong Python là IMMUTABLE (không thể thay đổi)
# Khác với PHP, không thể thay đổi từng ký tự

text = "Hello"
# text[0] = "h"  # Error! TypeError

# Phải tạo string mới
text = "h" + text[1:]  # "hello"
print(text)

# ============================================
# 9. USEFUL STRING OPERATIONS
# ============================================

# Length
print(len("Hello"))  # 5 (PHP: strlen)

# Check substring
print("World" in "Hello, World!")  # True (PHP: strpos !== false)

# Iterate over characters
for char in "Python":
    print(char, end=" ")  # P y t h o n
print()

# Reverse string
text = "Hello"
reversed_text = text[::-1]
print(reversed_text)  # olleH

# Check palindrome
word = "radar"
is_palindrome = word == word[::-1]
print(f"'{word}' is palindrome: {is_palindrome}")  # True

# ============================================
# 10. STRING METHODS - THÊM
# ============================================

# zfill - pad với zeros
print("42".zfill(5))  # 00042

# center, ljust, rjust
print("Hi".center(10, "-"))  # ----Hi----
print("Hi".ljust(10, "-"))   # Hi--------
print("Hi".rjust(10, "-"))   # --------Hi

# partition - split thành 3 phần
text = "Hello World Python"
print(text.partition(" "))  # ('Hello', ' ', 'World Python')

# maketrans & translate - thay thế nhiều ký tự
table = str.maketrans("aeiou", "12345")
print("hello".translate(table))  # h2ll4

# encode/decode
text = "Xin chào"
encoded = text.encode('utf-8')
print(encoded)  # b'Xin ch\xc3\xa0o'
decoded = encoded.decode('utf-8')
print(decoded)  # Xin chào


# ============================================
# CHẠY THỬ
# ============================================
if __name__ == "__main__":
    print("\n" + "="*50)
    print("DEMO: Strings")
    print("="*50)
    
    # Slicing
    text = "Python Programming"
    print(f"\nOriginal: {text}")
    print(f"First 6 chars: {text[:6]}")
    print(f"Reversed: {text[::-1]}")
    
    # Split & Join
    csv = "apple,banana,cherry"
    items = csv.split(",")
    print(f"\nSplit: {items}")
    print(f"Join with ' | ': {' | '.join(items)}")
    
    # Formatting
    product = "iPhone"
    price = 999.99
    print(f"\n{product:.<20} ${price:>10,.2f}")
    # iPhone.............. $    999.99
