"""
===========================================
BÀI 2: OPERATORS (TOÁN TỬ)
===========================================
Hầu hết giống PHP, nhưng có vài điểm khác biệt quan trọng
"""

# ============================================
# 1. ARITHMETIC OPERATORS (Toán tử số học)
# ============================================

a = 10
b = 3

print("Arithmetic Operators:")
print(f"{a} + {b} = {a + b}")   # Cộng: 13
print(f"{a} - {b} = {a - b}")   # Trừ: 7
print(f"{a} * {b} = {a * b}")   # Nhân: 30
print(f"{a} / {b} = {a / b}")   # Chia (float): 3.333...

# KHÁC PHP:
print(f"{a} // {b} = {a // b}")  # Chia lấy phần nguyên: 3 (PHP dùng intdiv())
print(f"{a} % {b} = {a % b}")    # Chia lấy dư: 1
print(f"{a} ** {b} = {a ** b}")  # Lũy thừa: 1000 (PHP dùng pow() hoặc **)

# ============================================
# 2. ASSIGNMENT OPERATORS (Toán tử gán)
# ============================================

x = 10
print("\nAssignment Operators:")

x += 5   # x = x + 5
print(f"x += 5: {x}")  # 15

x -= 3   # x = x - 3
print(f"x -= 3: {x}")  # 12

x *= 2   # x = x * 2
print(f"x *= 2: {x}")  # 24

x /= 4   # x = x / 4
print(f"x /= 4: {x}")  # 6.0

x //= 2  # x = x // 2
print(f"x //= 2: {x}")  # 3.0

x **= 2  # x = x ** 2
print(f"x **= 2: {x}")  # 9.0

# KHÔNG CÓ trong Python: ++, --
# PHP: $i++, $i--, ++$i, --$i
# Python: phải dùng i += 1, i -= 1

# ============================================
# 3. COMPARISON OPERATORS (Toán tử so sánh)
# ============================================

a = 10
b = 5
c = 10

print("\nComparison Operators:")
print(f"{a} == {c}: {a == c}")   # Equal: True
print(f"{a} != {b}: {a != b}")   # Not equal: True
print(f"{a} > {b}: {a > b}")     # Greater: True
print(f"{a} < {b}: {a < b}")     # Less: False
print(f"{a} >= {c}: {a >= c}")   # Greater or equal: True
print(f"{a} <= {b}: {a <= b}")   # Less or equal: False

# KHÁC PHP: Python có chained comparison
# PHP: $a > $b && $b > $c
# Python:
x = 5
print(f"\n1 < {x} < 10: {1 < x < 10}")  # True (chained!)
print(f"1 < {x} < 3: {1 < x < 3}")      # False

# ============================================
# 4. LOGICAL OPERATORS (Toán tử logic)
# ============================================

# KHÁC PHP: Dùng từ khóa thay vì symbols
# PHP: && || !
# Python: and or not

print("\nLogical Operators:")
print(f"True and False: {True and False}")   # False
print(f"True or False: {True or False}")     # True
print(f"not True: {not True}")               # False

# Ví dụ thực tế
age = 25
has_license = True

can_drive = age >= 18 and has_license
print(f"Can drive: {can_drive}")  # True

# Short-circuit evaluation (giống PHP)
# and: nếu vế trái False, không check vế phải
# or: nếu vế trái True, không check vế phải

# ============================================
# 5. IDENTITY OPERATORS (Toán tử định danh)
# ============================================

# is: kiểm tra cùng object (không chỉ giá trị)
# is not: kiểm tra khác object

print("\nIdentity Operators:")

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a == b: {a == b}")      # True (cùng giá trị)
print(f"a is b: {a is b}")      # False (khác object)
print(f"a is c: {a is c}")      # True (cùng object)

# Thường dùng với None
x = None
print(f"x is None: {x is None}")  # True (nên dùng is với None)

# ============================================
# 6. MEMBERSHIP OPERATORS (Toán tử thành viên)
# ============================================

# in: kiểm tra có trong collection
# not in: kiểm tra không có trong collection

# PHP: in_array($item, $array)
# Python: item in list

print("\nMembership Operators:")

fruits = ["apple", "banana", "cherry"]
print(f"'apple' in fruits: {'apple' in fruits}")      # True
print(f"'grape' in fruits: {'grape' in fruits}")      # False
print(f"'grape' not in fruits: {'grape' not in fruits}")  # True

# Cũng hoạt động với string
text = "Hello, World!"
print(f"'World' in text: {'World' in text}")  # True

# Và với dictionary (check keys)
person = {"name": "John", "age": 30}
print(f"'name' in person: {'name' in person}")  # True

# ============================================
# 7. BITWISE OPERATORS (Toán tử bit)
# ============================================

# Giống PHP
a = 5   # 0101 in binary
b = 3   # 0011 in binary

print("\nBitwise Operators:")
print(f"{a} & {b} = {a & b}")   # AND: 1 (0001)
print(f"{a} | {b} = {a | b}")   # OR: 7 (0111)
print(f"{a} ^ {b} = {a ^ b}")   # XOR: 6 (0110)
print(f"~{a} = {~a}")           # NOT: -6
print(f"{a} << 1 = {a << 1}")   # Left shift: 10
print(f"{a} >> 1 = {a >> 1}")   # Right shift: 2

# ============================================
# 8. TERNARY OPERATOR
# ============================================

# PHP: $result = $condition ? $value1 : $value2;
# Python: result = value1 if condition else value2

age = 20
status = "adult" if age >= 18 else "minor"
print(f"\nTernary: {status}")  # adult

# Nested ternary (không khuyến khích)
score = 85
grade = "A" if score >= 90 else "B" if score >= 80 else "C" if score >= 70 else "F"
print(f"Grade: {grade}")  # B

# ============================================
# 9. WALRUS OPERATOR (:=) - Python 3.8+
# ============================================

# Gán và sử dụng giá trị trong cùng expression
# Không có trong PHP

print("\nWalrus Operator:")

# Thay vì:
# data = get_data()
# if data:
#     process(data)

# Có thể viết:
# if (data := get_data()):
#     process(data)

# Ví dụ đơn giản:
numbers = [1, 2, 3, 4, 5]
if (n := len(numbers)) > 3:
    print(f"List có {n} phần tử, nhiều hơn 3")

# Trong list comprehension
# [y for x in data if (y := expensive_function(x)) is not None]


# ============================================
# CHẠY THỬ
# ============================================
if __name__ == "__main__":
    print("\n" + "="*50)
    print("DEMO: Operators")
    print("="*50)
    
    # Chained comparison
    x = 15
    print(f"\n10 < {x} < 20: {10 < x < 20}")
    
    # Membership
    languages = ["Python", "PHP", "JavaScript"]
    lang = "Python"
    print(f"'{lang}' in languages: {lang in languages}")
    
    # Ternary
    score = 75
    result = "Pass" if score >= 60 else "Fail"
    print(f"Score {score}: {result}")
