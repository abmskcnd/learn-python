# ==============================================================================
# 📚 PYTHON TUPLES - Immutable List
# ==============================================================================
# Dành cho PHP Developer chuyển sang Python
# ==============================================================================

"""
🔄 TUPLE LÀ GÌ?

Tuple giống như List nhưng KHÔNG THỂ THAY ĐỔI (immutable).
Một khi đã tạo, bạn không thể thêm, xóa, hay sửa phần tử.

PHP không có khái niệm tương đương trực tiếp.
Gần nhất là const array trong PHP 5.6+, nhưng vẫn khác.

⭐ KHI NÀO DÙNG TUPLE?
- Dữ liệu không nên thay đổi (tọa độ, ngày tháng, config)
- Return nhiều giá trị từ function
- Dictionary keys (list không thể làm key)
- Performance tốt hơn list một chút
"""

# ==============================================================================
# 1. KHỞI TẠO TUPLE
# ==============================================================================

# Cách 1: Dùng dấu ngoặc tròn ()
fruits = ("apple", "banana", "cherry")
print(f"Tuple fruits: {fruits}")
print(f"Type: {type(fruits)}")  # <class 'tuple'>

# Cách 2: Không cần ngoặc (tuple packing)
coordinates = 10, 20, 30
print(f"Coordinates: {coordinates}")  # (10, 20, 30)

# Cách 3: Dùng tuple() constructor
numbers = tuple([1, 2, 3, 4, 5])  # Chuyển list thành tuple
print(f"Numbers từ list: {numbers}")

# Cách 4: Tuple rỗng
empty_tuple = ()
empty_tuple2 = tuple()

# ⚠️ QUAN TRỌNG: Tuple với 1 phần tử PHẢI có dấu phẩy!
single = ("apple",)  # Đây là tuple
not_tuple = ("apple")  # Đây là string!

print(f"single type: {type(single)}")      # <class 'tuple'>
print(f"not_tuple type: {type(not_tuple)}")  # <class 'str'>

# Cách khác tạo single-element tuple
single2 = "apple",
print(f"single2: {single2}")  # ('apple',)

# ==============================================================================
# 2. TRUY CẬP PHẦN TỬ (GIỐNG LIST)
# ==============================================================================

fruits = ("apple", "banana", "cherry", "date", "elderberry")

# Indexing - giống hệt list
print(f"Phần tử đầu: {fruits[0]}")      # apple
print(f"Phần tử cuối: {fruits[-1]}")    # elderberry
print(f"Phần tử áp cuối: {fruits[-2]}")  # date

# Slicing - giống hệt list
print(f"2 phần tử đầu: {fruits[:2]}")   # ('apple', 'banana')
print(f"Từ index 2: {fruits[2:]}")      # ('cherry', 'date', 'elderberry')
print(f"Đảo ngược: {fruits[::-1]}")     # ('elderberry', 'date', 'cherry', 'banana', 'apple')

# ==============================================================================
# 3. TUPLE LÀ IMMUTABLE (KHÔNG THỂ THAY ĐỔI)
# ==============================================================================

fruits = ("apple", "banana", "cherry")

# ❌ Không thể thay đổi phần tử
# fruits[0] = "avocado"  # TypeError: 'tuple' object does not support item assignment

# ❌ Không thể thêm phần tử
# fruits.append("date")  # AttributeError: 'tuple' object has no attribute 'append'

# ❌ Không thể xóa phần tử
# del fruits[0]  # TypeError: 'tuple' object doesn't support item deletion

# ✅ Nhưng có thể xóa cả tuple
# del fruits  # Xóa biến fruits

# ==============================================================================
# 4. "THAY ĐỔI" TUPLE (WORKAROUND)
# ==============================================================================

"""
Nếu thực sự cần thay đổi, phải chuyển thành list, sửa, rồi chuyển lại.
Nhưng đây là anti-pattern - nếu cần thay đổi, hãy dùng list từ đầu!
"""

fruits = ("apple", "banana", "cherry")

# Chuyển thành list, sửa, chuyển lại
temp_list = list(fruits)
temp_list[0] = "avocado"
temp_list.append("date")
fruits = tuple(temp_list)

print(f"Tuple mới: {fruits}")  # ('avocado', 'banana', 'cherry', 'date')

# Nối 2 tuple (tạo tuple mới)
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined = tuple1 + tuple2
print(f"Nối tuple: {combined}")  # (1, 2, 3, 4, 5, 6)

# Nhân tuple (tạo tuple mới)
repeated = tuple1 * 3
print(f"Nhân tuple: {repeated}")  # (1, 2, 3, 1, 2, 3, 1, 2, 3)

# ==============================================================================
# 5. TUPLE UNPACKING (RẤT QUAN TRỌNG!)
# ==============================================================================

"""
Đây là tính năng rất mạnh của Python, thường dùng với tuple.
PHP 7.1+ có list() tương tự nhưng Python linh hoạt hơn nhiều.
"""

# Unpacking cơ bản
coordinates = (10, 20, 30)
x, y, z = coordinates
print(f"x={x}, y={y}, z={z}")  # x=10, y=20, z=30

# Unpacking trong function return
def get_user_info():
    return ("Alice", 25, "alice@example.com")

name, age, email = get_user_info()
print(f"Name: {name}, Age: {age}, Email: {email}")

# ⭐ Extended unpacking với *
numbers = (1, 2, 3, 4, 5, 6, 7)

first, *middle, last = numbers
print(f"first={first}")    # 1
print(f"middle={middle}")  # [2, 3, 4, 5, 6] - chú ý: middle là LIST!
print(f"last={last}")      # 7

# Lấy phần tử đầu
first, *rest = numbers
print(f"first={first}, rest={rest}")  # first=1, rest=[2, 3, 4, 5, 6, 7]

# Lấy phần tử cuối
*rest, last = numbers
print(f"rest={rest}, last={last}")  # rest=[1, 2, 3, 4, 5, 6], last=7

# Bỏ qua giá trị với _ (underscore)
name, _, email = ("Alice", 25, "alice@example.com")
print(f"Chỉ cần name và email: {name}, {email}")

# Bỏ qua nhiều giá trị
first, *_, last = (1, 2, 3, 4, 5)
print(f"Chỉ lấy đầu và cuối: {first}, {last}")

# ==============================================================================
# 6. HOÁN ĐỔI GIÁ TRỊ (SWAP)
# ==============================================================================

"""
Python cho phép swap không cần biến tạm!
Đây thực chất là tuple packing và unpacking.
"""

a = 10
b = 20

# PHP cần biến tạm:
# $temp = $a;
# $a = $b;
# $b = $temp;

# Python - swap một dòng!
a, b = b, a
print(f"Sau swap: a={a}, b={b}")  # a=20, b=10

# Hoán đổi 3 biến
x, y, z = 1, 2, 3
x, y, z = z, x, y
print(f"x={x}, y={y}, z={z}")  # x=3, y=1, z=2

# ==============================================================================
# 7. CÁC METHODS CỦA TUPLE
# ==============================================================================

"""
Tuple chỉ có 2 methods vì nó immutable!
"""

numbers = (1, 2, 3, 2, 4, 2, 5)

# count() - Đếm số lần xuất hiện
count_2 = numbers.count(2)
print(f"Số 2 xuất hiện: {count_2} lần")  # 3

# index() - Tìm vị trí
index_of_3 = numbers.index(3)
print(f"Số 3 ở vị trí: {index_of_3}")  # 2

# ⚠️ index() raise ValueError nếu không tìm thấy
# numbers.index(99)  # ValueError: tuple.index(x): x not in tuple

# Kiểm tra trước khi tìm
if 99 in numbers:
    print(numbers.index(99))
else:
    print("99 không có trong tuple")

# ==============================================================================
# 8. CÁC HÀM BUILT-IN VỚI TUPLE
# ==============================================================================

numbers = (5, 2, 8, 1, 9, 3)

print(f"Độ dài: {len(numbers)}")     # 6
print(f"Max: {max(numbers)}")        # 9
print(f"Min: {min(numbers)}")        # 1
print(f"Tổng: {sum(numbers)}")       # 28

# sorted() trả về LIST, không phải tuple!
sorted_list = sorted(numbers)
print(f"Sorted (list): {sorted_list}")  # [1, 2, 3, 5, 8, 9]

# Muốn tuple đã sort:
sorted_tuple = tuple(sorted(numbers))
print(f"Sorted (tuple): {sorted_tuple}")  # (1, 2, 3, 5, 8, 9)

# reversed() trả về iterator
reversed_tuple = tuple(reversed(numbers))
print(f"Reversed: {reversed_tuple}")  # (3, 9, 1, 8, 2, 5)

# ==============================================================================
# 9. TUPLE TRONG VÒNG LẶP
# ==============================================================================

fruits = ("apple", "banana", "cherry")

# Duyệt đơn giản
print("\nDuyệt tuple:")
for fruit in fruits:
    print(f"  - {fruit}")

# Duyệt với index
print("\nDuyệt với index:")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# Duyệt nhiều tuple song song
names = ("Alice", "Bob", "Charlie")
ages = (25, 30, 35)
cities = ("Hanoi", "HCMC", "Danang")

print("\nDuyệt nhiều tuple:")
for name, age, city in zip(names, ages, cities):
    print(f"  {name}, {age} tuổi, sống ở {city}")

# ==============================================================================
# 10. TUPLE LÀM DICTIONARY KEY
# ==============================================================================

"""
⭐ List KHÔNG THỂ làm dictionary key vì mutable.
   Tuple CÓ THỂ làm dictionary key vì immutable!
"""

# Ứng dụng: Lưu trữ theo tọa độ
locations = {
    (10.8231, 106.6297): "Ho Chi Minh City",
    (21.0285, 105.8542): "Hanoi",
    (16.0544, 108.2022): "Da Nang"
}

print(f"\nVị trí tại (21.0285, 105.8542): {locations[(21.0285, 105.8542)]}")

# Ứng dụng: Cache với multiple keys
cache = {}
cache[("user", 1)] = {"name": "Alice"}
cache[("user", 2)] = {"name": "Bob"}
cache[("product", 1)] = {"name": "iPhone"}

print(f"Cache user 1: {cache[('user', 1)]}")

# ==============================================================================
# 11. NAMED TUPLE (NÂNG CAO)
# ==============================================================================

"""
Named tuple cho phép truy cập phần tử bằng tên thay vì index.
Giống như một struct đơn giản hoặc class nhẹ.
"""

from collections import namedtuple

# Định nghĩa named tuple
Point = namedtuple('Point', ['x', 'y'])
Person = namedtuple('Person', ['name', 'age', 'email'])

# Sử dụng
p1 = Point(10, 20)
print(f"\nNamed Tuple Point: {p1}")
print(f"x = {p1.x}, y = {p1.y}")  # Truy cập bằng tên
print(f"x = {p1[0]}, y = {p1[1]}")  # Vẫn có thể dùng index

person = Person("Alice", 25, "alice@example.com")
print(f"Person: {person}")
print(f"Name: {person.name}, Age: {person.age}")

# Unpack vẫn hoạt động
name, age, email = person
print(f"Unpacked: {name}, {age}, {email}")

# _asdict() - Chuyển thành dictionary
person_dict = person._asdict()
print(f"As dict: {person_dict}")

# _replace() - Tạo tuple mới với giá trị thay thế
older_person = person._replace(age=30)
print(f"Older person: {older_person}")

# ==============================================================================
# 12. TUPLE VS LIST - KHI NÀO DÙNG GÌ?
# ==============================================================================

"""
📋 DÙNG TUPLE KHI:
✅ Dữ liệu không cần thay đổi (coordinates, dates, RGB colors)
✅ Muốn đảm bảo data integrity
✅ Làm dictionary key
✅ Return nhiều giá trị từ function
✅ Cần performance tốt hơn một chút
✅ Khi dữ liệu có ý nghĩa theo vị trí (x, y, z)

📋 DÙNG LIST KHI:
✅ Cần thêm/xóa/sửa phần tử
✅ Collection có thể thay đổi size
✅ Dữ liệu cùng loại, số lượng không cố định
"""

# Ví dụ tuple phù hợp:
rgb_red = (255, 0, 0)
coordinate = (10.5, 20.3)
date_of_birth = (1990, 5, 15)
database_config = ("localhost", 3306, "mydb")

# Ví dụ list phù hợp:
shopping_cart = ["apple", "banana"]  # Có thể thêm/xóa
user_ids = [1, 2, 3, 4]  # Có thể thay đổi

# ==============================================================================
# 📝 TÓM TẮT SO SÁNH TUPLE VS LIST
# ==============================================================================

"""
| Đặc điểm           | Tuple           | List            |
|--------------------|-----------------|-----------------|
| Syntax             | (1, 2, 3)       | [1, 2, 3]       |
| Mutable            | ❌ Không        | ✅ Có           |
| Methods            | 2 (count,index) | Nhiều           |
| Performance        | Nhanh hơn       | Chậm hơn        |
| Memory             | Ít hơn          | Nhiều hơn       |
| Dict key           | ✅ Được         | ❌ Không        |
| Hashable           | ✅ Có           | ❌ Không        |
| Use case           | Fixed data      | Dynamic data    |
"""

# ==============================================================================
# 🎯 CHẠY THỬ
# ==============================================================================

if __name__ == "__main__":
    print("\n" + "="*50)
    print("🎯 VÍ DỤ TỔNG HỢP")
    print("="*50)
    
    # Ví dụ: Quản lý điểm của sinh viên
    # Tuple vì điểm đã chấm không nên thay đổi
    
    # Named tuple cho rõ ràng hơn
    StudentScore = namedtuple('StudentScore', ['name', 'math', 'physics', 'chemistry'])
    
    students = [
        StudentScore("Alice", 9.0, 8.5, 9.5),
        StudentScore("Bob", 7.5, 8.0, 7.0),
        StudentScore("Charlie", 8.0, 9.0, 8.5),
    ]
    
    print("\n📊 Bảng điểm sinh viên:")
    print("-" * 50)
    print(f"{'Tên':<12} {'Toán':>6} {'Lý':>6} {'Hóa':>6} {'TB':>6}")
    print("-" * 50)
    
    for student in students:
        avg = (student.math + student.physics + student.chemistry) / 3
        print(f"{student.name:<12} {student.math:>6.1f} {student.physics:>6.1f} {student.chemistry:>6.1f} {avg:>6.2f}")
    
    # Function trả về tuple
    def get_min_max_avg(scores):
        return min(scores), max(scores), sum(scores) / len(scores)
    
    math_scores = tuple(s.math for s in students)
    min_score, max_score, avg_score = get_min_max_avg(math_scores)
    
    print("-" * 50)
    print(f"\n📈 Thống kê điểm Toán:")
    print(f"  Min: {min_score}, Max: {max_score}, Avg: {avg_score:.2f}")
    
    print("\n✅ Hoàn thành bài học về Tuple!")
