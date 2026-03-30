# ==============================================================================
# 📚 LIST COMPREHENSION - Tính năng đặc trưng của Python
# ==============================================================================
# Dành cho PHP Developer chuyển sang Python
# ==============================================================================

"""
🔄 LIST COMPREHENSION LÀ GÌ?

Cách viết ngắn gọn để tạo list từ iterable khác.
PHP không có tính năng tương đương, phải dùng foreach + array_push.

Python:
    squares = [x**2 for x in range(10)]

PHP tương đương:
    $squares = [];
    foreach (range(0, 9) as $x) {
        $squares[] = $x ** 2;
    }

⭐ ƯU ĐIỂM:
- Code ngắn gọn, dễ đọc
- Nhanh hơn loop thường
- Pythonic style (idiomatic)
"""

# ==============================================================================
# 1. CÚ PHÁP CƠ BẢN
# ==============================================================================

"""
CÚ PHÁP:
    [expression for item in iterable]
    
Tương đương:
    result = []
    for item in iterable:
        result.append(expression)
"""

# Ví dụ 1: Bình phương các số
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")  # [1, 4, 9, 16, 25]

# Tương đương với:
squares_manual = []
for x in range(1, 6):
    squares_manual.append(x**2)
print(f"Squares manual: {squares_manual}")

# Ví dụ 2: Chuyển string thành uppercase
fruits = ['apple', 'banana', 'cherry']
upper_fruits = [fruit.upper() for fruit in fruits]
print(f"Upper fruits: {upper_fruits}")  # ['APPLE', 'BANANA', 'CHERRY']

# Ví dụ 3: Lấy độ dài của từng string
names = ['Alice', 'Bob', 'Charlie', 'David']
lengths = [len(name) for name in names]
print(f"Lengths: {lengths}")  # [5, 3, 7, 5]

# ==============================================================================
# 2. COMPREHENSION VỚI ĐIỀU KIỆN (IF)
# ==============================================================================

"""
CÚ PHÁP:
    [expression for item in iterable if condition]
    
Tương đương:
    result = []
    for item in iterable:
        if condition:
            result.append(expression)
"""

# Ví dụ 1: Chỉ lấy số chẵn
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [x for x in numbers if x % 2 == 0]
print(f"\nSố chẵn: {evens}")  # [2, 4, 6, 8, 10]

# Ví dụ 2: Lọc số dương
mixed = [-5, -2, 0, 3, 8, -1, 10]
positives = [x for x in mixed if x > 0]
print(f"Số dương: {positives}")  # [3, 8, 10]

# Ví dụ 3: Lọc string dài hơn 5 ký tự
words = ['apple', 'hi', 'banana', 'cat', 'cherry', 'a']
long_words = [word for word in words if len(word) > 5]
print(f"Từ dài: {long_words}")  # ['banana', 'cherry']

# Ví dụ 4: Lọc và transform
numbers = [1, 2, 3, 4, 5, 6]
even_squares = [x**2 for x in numbers if x % 2 == 0]
print(f"Bình phương số chẵn: {even_squares}")  # [4, 16, 36]

# ==============================================================================
# 3. COMPREHENSION VỚI IF-ELSE
# ==============================================================================

"""
CÚ PHÁP:
    [expression_if_true if condition else expression_if_false for item in iterable]
    
⚠️ LƯU Ý: if-else phải ĐẶT TRƯỚC for!
"""

# Ví dụ 1: Phân loại số chẵn/lẻ
numbers = [1, 2, 3, 4, 5, 6]
labels = ['even' if x % 2 == 0 else 'odd' for x in numbers]
print(f"\nLabels: {labels}")  # ['odd', 'even', 'odd', 'even', 'odd', 'even']

# Ví dụ 2: Thay thế giá trị âm bằng 0
values = [5, -3, 8, -1, 0, 4, -2]
non_negative = [x if x >= 0 else 0 for x in values]
print(f"Non-negative: {non_negative}")  # [5, 0, 8, 0, 0, 4, 0]

# Ví dụ 3: Phân loại điểm
scores = [85, 45, 92, 67, 55, 88]
grades = ['Pass' if score >= 60 else 'Fail' for score in scores]
print(f"Grades: {grades}")  # ['Pass', 'Fail', 'Pass', 'Pass', 'Fail', 'Pass']

# Ví dụ 4: Xử lý None
data = [1, None, 3, None, 5]
clean = [x if x is not None else 0 for x in data]
print(f"Clean data: {clean}")  # [1, 0, 3, 0, 5]

# ==============================================================================
# 4. NESTED COMPREHENSION (LỒNG NHAU)
# ==============================================================================

"""
CÚ PHÁP:
    [expression for item1 in iterable1 for item2 in iterable2]
    
Tương đương:
    result = []
    for item1 in iterable1:
        for item2 in iterable2:
            result.append(expression)
"""

# Ví dụ 1: Tích Descartes
colors = ['red', 'green', 'blue']
sizes = ['S', 'M', 'L']
combinations = [(color, size) for color in colors for size in sizes]
print(f"\nCombinations: {combinations}")
# [('red', 'S'), ('red', 'M'), ('red', 'L'), ('green', 'S'), ...]

# Ví dụ 2: Nhân ma trận với scalar
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(f"Flattened: {flattened}")  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Ví dụ 3: Tạo ma trận
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(f"Matrix:")
for row in matrix:
    print(f"  {row}")
# [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# Ví dụ 4: Nested với điều kiện
pairs = [(x, y) for x in range(1, 5) for y in range(1, 5) if x != y]
print(f"Pairs (x != y): {pairs}")

# ==============================================================================
# 5. DICT COMPREHENSION
# ==============================================================================

"""
CÚ PHÁP:
    {key_expr: value_expr for item in iterable}
"""

# Ví dụ 1: Tạo dict từ list
numbers = [1, 2, 3, 4, 5]
squares_dict = {x: x**2 for x in numbers}
print(f"\nSquares dict: {squares_dict}")  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Ví dụ 2: Đảo ngược dict
original = {'a': 1, 'b': 2, 'c': 3}
reversed_dict = {v: k for k, v in original.items()}
print(f"Reversed: {reversed_dict}")  # {1: 'a', 2: 'b', 3: 'c'}

# Ví dụ 3: Lọc dict
scores = {'Alice': 85, 'Bob': 45, 'Charlie': 92, 'David': 67}
passed = {name: score for name, score in scores.items() if score >= 60}
print(f"Passed: {passed}")

# Ví dụ 4: Transform keys và values
fruits = {'apple': 2, 'banana': 3, 'cherry': 5}
upper_fruits = {k.upper(): v * 2 for k, v in fruits.items()}
print(f"Upper fruits: {upper_fruits}")

# Ví dụ 5: Từ 2 list tạo dict
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
name_age = {name: age for name, age in zip(names, ages)}
print(f"Name-Age: {name_age}")

# ==============================================================================
# 6. SET COMPREHENSION
# ==============================================================================

"""
CÚ PHÁP:
    {expression for item in iterable}
"""

# Ví dụ 1: Set bình phương
squares_set = {x**2 for x in range(-5, 6)}
print(f"\nSquares set: {squares_set}")  # Tự động loại bỏ duplicate

# Ví dụ 2: Unique lengths
words = ['apple', 'hi', 'banana', 'cat', 'cherry', 'a', 'dog']
unique_lengths = {len(word) for word in words}
print(f"Unique lengths: {unique_lengths}")  # {1, 2, 3, 5, 6}

# Ví dụ 3: Unique uppercase letters
text = "Hello World Python Programming"
unique_upper = {char for char in text if char.isupper()}
print(f"Unique uppercase: {unique_upper}")

# ==============================================================================
# 7. TUPLE TRONG COMPREHENSION
# ==============================================================================

"""
⚠️ Không có tuple comprehension!
() với for tạo ra GENERATOR, không phải tuple.
Để tạo tuple, dùng tuple() bọc generator hoặc list comprehension.
"""

# ❌ Đây không phải tuple comprehension
gen = (x**2 for x in range(5))
print(f"\nType: {type(gen)}")  # <class 'generator'>

# ✅ Tạo tuple từ comprehension
tuple1 = tuple(x**2 for x in range(5))
print(f"Tuple: {tuple1}")  # (0, 1, 4, 9, 16)

# Hoặc
tuple2 = tuple([x**2 for x in range(5)])
print(f"Tuple2: {tuple2}")

# ==============================================================================
# 8. ỨNG DỤNG THỰC TẾ
# ==============================================================================

print("\n" + "="*60)
print("🎯 ỨNG DỤNG THỰC TẾ")
print("="*60)

# 1. Làm sạch dữ liệu
print("\n1️⃣ Làm sạch dữ liệu:")
raw_data = ['  Alice  ', 'Bob', '  Charlie  ', '', 'David']
clean_data = [name.strip() for name in raw_data if name.strip()]
print(f"Clean: {clean_data}")

# 2. Parse và transform
print("\n2️⃣ Parse string thành int:")
str_numbers = ['1', '2', '3', '4', '5']
int_numbers = [int(x) for x in str_numbers]
print(f"Integers: {int_numbers}")

# 3. Lọc và extract
print("\n3️⃣ Lấy email từ dict:")
users = [
    {'name': 'Alice', 'email': 'alice@example.com'},
    {'name': 'Bob', 'email': 'bob@example.com'},
    {'name': 'Charlie', 'email': 'charlie@example.com'}
]
emails = [user['email'] for user in users]
print(f"Emails: {emails}")

# 4. Flatten nested list
print("\n4️⃣ Flatten nested list:")
nested = [[1, 2], [3, 4], [5, 6]]
flat = [num for sublist in nested for num in sublist]
print(f"Flat: {flat}")

# 5. Filter với multiple conditions
print("\n5️⃣ Filter multiple conditions:")
numbers = range(1, 101)
fizzbuzz = [n for n in numbers if n % 3 == 0 and n % 5 == 0]
print(f"Chia hết cho 3 và 5: {fizzbuzz[:5]}")  # [15, 30, 45, 60, 75]

# 6. Create lookup dict
print("\n6️⃣ Create lookup dict:")
students = ['Alice', 'Bob', 'Charlie', 'David']
student_ids = {name: i for i, name in enumerate(students, start=1)}
print(f"Student IDs: {student_ids}")

# 7. Group by property
print("\n7️⃣ Group by length:")
words = ['apple', 'hi', 'banana', 'cat', 'cherry', 'a', 'dog']
by_length = {}
for word in words:
    length = len(word)
    if length not in by_length:
        by_length[length] = []
    by_length[length].append(word)
print(f"By length: {by_length}")

# Hoặc dùng comprehension + grouping
from collections import defaultdict
by_length2 = defaultdict(list)
[by_length2[len(word)].append(word) for word in words]
print(f"By length2: {dict(by_length2)}")

# ==============================================================================
# 9. PERFORMANCE COMPARISON
# ==============================================================================

print("\n" + "="*60)
print("⚡ PERFORMANCE COMPARISON")
print("="*60)

import time

# Tạo list 1 triệu phần tử
n = 1000000

# Method 1: List comprehension
start = time.time()
squares1 = [x**2 for x in range(n)]
time1 = time.time() - start
print(f"List comprehension: {time1:.4f}s")

# Method 2: Loop thường
start = time.time()
squares2 = []
for x in range(n):
    squares2.append(x**2)
time2 = time.time() - start
print(f"Regular loop:       {time2:.4f}s")

# Method 3: map()
start = time.time()
squares3 = list(map(lambda x: x**2, range(n)))
time3 = time.time() - start
print(f"map():              {time3:.4f}s")

print(f"\nList comprehension nhanh hơn loop: {time2/time1:.2f}x")

# ==============================================================================
# 10. BEST PRACTICES & TIPS
# ==============================================================================

"""
✅ KHI NÀO DÙNG COMPREHENSION:
- Logic đơn giản, dễ đọc
- Transform/filter đơn giản
- Tạo list/dict/set từ iterable khác

❌ KHI NÀO KHÔNG NÊN DÙNG:
- Logic phức tạp (> 2-3 dòng)
- Side effects (print, write file, etc.)
- Nested quá sâu (khó đọc)

👍 GOOD EXAMPLES:
"""

# Good: Đơn giản, dễ đọc
good_squares = [x**2 for x in range(10)]
some_numbers = [1, 2, 3, 4, 5, 6]
good_evens = [x for x in some_numbers if x % 2 == 0]
some_strings = ['hello', 'world']
good_upper = [s.upper() for s in some_strings]

# Good: Transform dict
old_prices = {'apple': 10, 'banana': 5}
new_prices = {item: price * 1.1 for item, price in old_prices.items()}

"""
👎 BAD EXAMPLES:
"""

# Bad: Logic phức tạp - nên dùng loop thường
# result = [x * 2 if x > 10 else x * 3 if x > 5 else x for x in numbers if x > 0]

# Bad: Side effect - KHÔNG BAO GIỜ LÀM NHƯ VẦY!
# [print(x) for x in numbers]  # ❌ Dùng: for x in numbers: print(x)

# Bad: Nested quá sâu - khó đọc
# result = [y for x in matrix for y in x if y > 0 for z in range(y) if z % 2 == 0]

"""
💡 TIPS:
1. Giữ comprehension ngắn gọn (1 dòng nếu được)
2. Tên biến rõ ràng
3. Ưu tiên dễ đọc hơn là ngắn gọn
4. Phức tạp → dùng loop thường
5. Có thể chia thành nhiều bước
"""

# ==============================================================================
# 📝 TÓM TẮT
# ==============================================================================

"""
📋 CÁC LOẠI COMPREHENSION:

1. LIST COMPREHENSION:
   [expr for item in iterable]
   [expr for item in iterable if condition]
   [expr_if if cond else expr_else for item in iterable]

2. DICT COMPREHENSION:
   {key: value for item in iterable}
   {key: value for item in iterable if condition}

3. SET COMPREHENSION:
   {expr for item in iterable}
   {expr for item in iterable if condition}

4. GENERATOR EXPRESSION (không phải tuple):
   (expr for item in iterable)

⭐ LỢI ÍCH:
✅ Code ngắn gọn, dễ đọc
✅ Nhanh hơn loop thường
✅ Pythonic (idiomatic)
✅ Dễ debug hơn complex loop

⚠️ CẢNH BÁO:
❌ Đừng lạm dụng - phức tạp thì dùng loop
❌ Không side effects trong comprehension
❌ Nested quá 2 cấp → khó đọc
"""

# ==============================================================================
# 🎯 CHẠY THỬ
# ==============================================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🎯 VÍ DỤ TỔNG HỢP: XỬ LÝ DỮ LIỆU SINH VIÊN")
    print("="*60)
    
    # Data thô
    students = [
        {'name': 'Alice', 'scores': [85, 90, 88], 'active': True},
        {'name': 'Bob', 'scores': [45, 50, 48], 'active': True},
        {'name': 'Charlie', 'scores': [92, 95, 90], 'active': False},
        {'name': 'David', 'scores': [67, 70, 65], 'active': True},
        {'name': 'Eve', 'scores': [55, 58, 52], 'active': True}
    ]
    
    # 1. Tính điểm trung bình
    avg_scores = {
        student['name']: sum(student['scores']) / len(student['scores'])
        for student in students
    }
    print("\n📊 Điểm trung bình:")
    for name, avg in avg_scores.items():
        print(f"  {name}: {avg:.2f}")
    
    # 2. Lọc sinh viên đạt (>= 60) và active
    passed = [
        student['name']
        for student in students
        if sum(student['scores']) / len(student['scores']) >= 60
        and student['active']
    ]
    print(f"\n✅ Sinh viên đạt và active: {passed}")
    
    # 3. Xếp hạng sinh viên
    ranked = sorted(
        [(s['name'], sum(s['scores']) / len(s['scores'])) for s in students],
        key=lambda x: x[1],
        reverse=True
    )
    print("\n🏆 Xếp hạng:")
    for rank, (name, avg) in enumerate(ranked, 1):
        print(f"  {rank}. {name}: {avg:.2f}")
    
    # 4. Tất cả điểm số (flatten)
    all_scores = [score for student in students for score in student['scores']]
    print(f"\n📈 Thống kê tất cả điểm:")
    print(f"  Min: {min(all_scores)}")
    print(f"  Max: {max(all_scores)}")
    print(f"  Avg: {sum(all_scores) / len(all_scores):.2f}")
    
    # 5. Grade distribution
    grades = [
        'A' if avg >= 90 else 'B' if avg >= 80 else 'C' if avg >= 70 else 'D' if avg >= 60 else 'F'
        for avg in avg_scores.values()
    ]
    from collections import Counter
    grade_dist = Counter(grades)
    print(f"\n📊 Phân phối điểm:")
    for grade, count in sorted(grade_dist.items()):
        print(f"  {grade}: {count} sinh viên")
    
    print("\n✅ Hoàn thành bài học về List Comprehension!")
