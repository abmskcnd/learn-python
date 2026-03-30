# ==============================================================================
# 📚 PYTHON LISTS - Tương tự Array trong PHP
# ==============================================================================
# Dành cho PHP Developer chuyển sang Python
# ==============================================================================

"""
🔄 SO SÁNH PHP vs PYTHON:

PHP:
    $arr = array(1, 2, 3);      // hoặc [1, 2, 3]
    $arr[] = 4;                  // thêm phần tử
    $arr[0];                     // truy cập phần tử
    count($arr);                 // đếm phần tử

Python:
    arr = [1, 2, 3]              # tạo list
    arr.append(4)                # thêm phần tử
    arr[0]                       # truy cập phần tử
    len(arr)                     # đếm phần tử
"""

# ==============================================================================
# 1. KHỞI TẠO LIST
# ==============================================================================

# Cách 1: Khởi tạo trực tiếp
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True, None]  # List có thể chứa nhiều kiểu dữ liệu

# Cách 2: Khởi tạo list rỗng
empty_list = []
empty_list2 = list()

# Cách 3: Khởi tạo từ range
numbers_range = list(range(1, 6))  # [1, 2, 3, 4, 5]
print(f"List từ range: {numbers_range}")

# Cách 4: Khởi tạo với giá trị lặp lại
zeros = [0] * 5  # [0, 0, 0, 0, 0]
print(f"List zeros: {zeros}")

# ==============================================================================
# 2. TRUY CẬP PHẦN TỬ (INDEXING)
# ==============================================================================

fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# Index bắt đầu từ 0 (giống PHP)
print(f"Phần tử đầu tiên: {fruits[0]}")  # apple
print(f"Phần tử thứ 2: {fruits[1]}")     # banana

# ⭐ KHÁC PHP: Python hỗ trợ index âm (đếm từ cuối)
print(f"Phần tử cuối cùng: {fruits[-1]}")   # elderberry
print(f"Phần tử áp cuối: {fruits[-2]}")     # date

"""
PHP không có negative index:
    $arr[-1] sẽ không hoạt động như Python
    PHP cần: $arr[count($arr) - 1]
"""

# ==============================================================================
# 3. SLICING (CẮT LIST) - ĐẶC TRƯNG PYTHON
# ==============================================================================

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Cú pháp: list[start:end:step]
# - start: vị trí bắt đầu (inclusive)
# - end: vị trí kết thúc (exclusive)
# - step: bước nhảy

print(f"Original: {numbers}")
print(f"[2:5] = {numbers[2:5]}")       # [2, 3, 4] - từ index 2 đến 4
print(f"[:4] = {numbers[:4]}")         # [0, 1, 2, 3] - từ đầu đến index 3
print(f"[6:] = {numbers[6:]}")         # [6, 7, 8, 9] - từ index 6 đến cuối
print(f"[::2] = {numbers[::2]}")       # [0, 2, 4, 6, 8] - lấy chẵn index
print(f"[1::2] = {numbers[1::2]}")     # [1, 3, 5, 7, 9] - lấy lẻ index
print(f"[::-1] = {numbers[::-1]}")     # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] - đảo ngược

"""
PHP tương đương:
    array_slice($arr, 2, 3);  // tương tự [2:5]
    
Python slicing mạnh hơn nhiều!
"""

# ==============================================================================
# 4. THAY ĐỔI PHẦN TỬ
# ==============================================================================

fruits = ["apple", "banana", "cherry"]

# Thay đổi 1 phần tử
fruits[1] = "blueberry"
print(f"Sau khi đổi: {fruits}")  # ['apple', 'blueberry', 'cherry']

# Thay đổi nhiều phần tử bằng slicing
fruits[0:2] = ["avocado", "blackberry"]
print(f"Sau slicing: {fruits}")  # ['avocado', 'blackberry', 'cherry']

# ==============================================================================
# 5. THÊM PHẦN TỬ
# ==============================================================================

fruits = ["apple", "banana"]

# append() - Thêm 1 phần tử vào cuối (PHP: $arr[] = value)
fruits.append("cherry")
print(f"Sau append: {fruits}")  # ['apple', 'banana', 'cherry']

# insert() - Thêm vào vị trí cụ thể (PHP: array_splice)
fruits.insert(1, "avocado")
print(f"Sau insert: {fruits}")  # ['apple', 'avocado', 'banana', 'cherry']

# extend() - Thêm nhiều phần tử (PHP: array_merge)
fruits.extend(["date", "elderberry"])
print(f"Sau extend: {fruits}")

# Hoặc dùng += operator
fruits += ["fig", "grape"]
print(f"Sau +=: {fruits}")

# ==============================================================================
# 6. XÓA PHẦN TỬ
# ==============================================================================

fruits = ["apple", "banana", "cherry", "date", "banana"]

# remove() - Xóa theo giá trị (chỉ xóa phần tử đầu tiên tìm thấy)
fruits.remove("banana")
print(f"Sau remove: {fruits}")  # ['apple', 'cherry', 'date', 'banana']

# pop() - Xóa theo index và trả về giá trị (PHP: array_pop với index cuối)
removed = fruits.pop(1)  # Xóa index 1
print(f"Đã xóa: {removed}")
print(f"Sau pop: {fruits}")

# pop() không có tham số - xóa phần tử cuối
last = fruits.pop()
print(f"Phần tử cuối bị xóa: {last}")

# del - Xóa theo index hoặc slice (PHP: unset)
fruits = ["apple", "banana", "cherry", "date"]
del fruits[0]
print(f"Sau del: {fruits}")  # ['banana', 'cherry', 'date']

del fruits[0:2]  # Xóa slice
print(f"Sau del slice: {fruits}")  # ['date']

# clear() - Xóa tất cả phần tử
fruits = ["apple", "banana"]
fruits.clear()
print(f"Sau clear: {fruits}")  # []

# ==============================================================================
# 7. TÌM KIẾM TRONG LIST
# ==============================================================================

fruits = ["apple", "banana", "cherry", "banana", "date"]

# Kiểm tra phần tử có tồn tại (PHP: in_array)
print(f"'banana' có trong list? {'banana' in fruits}")  # True
print(f"'grape' có trong list? {'grape' in fruits}")    # False

# Đếm số lần xuất hiện (PHP: array_count_values)
count_banana = fruits.count("banana")
print(f"'banana' xuất hiện {count_banana} lần")  # 2

# Tìm vị trí (PHP: array_search)
index = fruits.index("cherry")
print(f"'cherry' ở vị trí: {index}")  # 2

# ⚠️ Cẩn thận: index() sẽ raise ValueError nếu không tìm thấy
# Cách an toàn:
if "grape" in fruits:
    print(fruits.index("grape"))
else:
    print("'grape' không tồn tại")

# ==============================================================================
# 8. SẮP XẾP (SORTING)
# ==============================================================================

numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# sort() - Sắp xếp tại chỗ (thay đổi list gốc)
numbers.sort()
print(f"Tăng dần: {numbers}")  # [1, 1, 2, 3, 4, 5, 6, 9]

numbers.sort(reverse=True)
print(f"Giảm dần: {numbers}")  # [9, 6, 5, 4, 3, 2, 1, 1]

# sorted() - Trả về list mới (không thay đổi list gốc)
original = [3, 1, 4, 1, 5]
sorted_list = sorted(original)
print(f"Original: {original}")      # [3, 1, 4, 1, 5]
print(f"Sorted: {sorted_list}")     # [1, 1, 3, 4, 5]

# Sắp xếp theo custom key
words = ["banana", "pie", "Washington", "book"]
words.sort(key=len)  # Sắp xếp theo độ dài
print(f"Theo độ dài: {words}")  # ['pie', 'book', 'banana', 'Washington']

words.sort(key=str.lower)  # Sắp xếp không phân biệt hoa thường
print(f"Không phân biệt hoa thường: {words}")

# reverse() - Đảo ngược list
numbers = [1, 2, 3, 4, 5]
numbers.reverse()
print(f"Đảo ngược: {numbers}")  # [5, 4, 3, 2, 1]

# ==============================================================================
# 9. COPY LIST
# ==============================================================================

# ⚠️ QUAN TRỌNG: Assignment trong Python là reference, không phải copy!
original = [1, 2, 3]
reference = original  # Đây là reference, không phải copy!
reference.append(4)
print(f"Original bị thay đổi: {original}")  # [1, 2, 3, 4]

# Cách copy đúng:
original = [1, 2, 3]

# Cách 1: copy() method
copy1 = original.copy()

# Cách 2: list() constructor
copy2 = list(original)

# Cách 3: slicing
copy3 = original[:]

copy1.append(999)
print(f"Original không đổi: {original}")  # [1, 2, 3]
print(f"Copy đã thay đổi: {copy1}")       # [1, 2, 3, 999]

# ⚠️ LƯU Ý: Các cách trên chỉ là shallow copy
# Với nested list, cần deep copy:
import copy

nested = [[1, 2], [3, 4]]
deep_copied = copy.deepcopy(nested)
deep_copied[0][0] = 999
print(f"Nested original: {nested}")       # [[1, 2], [3, 4]]
print(f"Deep copied: {deep_copied}")      # [[999, 2], [3, 4]]

# ==============================================================================
# 10. CÁC HÀM HỮU ÍCH
# ==============================================================================

numbers = [1, 2, 3, 4, 5]

print(f"Độ dài: {len(numbers)}")     # 5 (PHP: count)
print(f"Tổng: {sum(numbers)}")       # 15 (PHP: array_sum)
print(f"Min: {min(numbers)}")        # 1 (PHP: min)
print(f"Max: {max(numbers)}")        # 5 (PHP: max)

# any() và all()
bools = [True, False, True]
print(f"any() - có ít nhất 1 True: {any(bools)}")  # True
print(f"all() - tất cả đều True: {all(bools)}")    # False

# enumerate() - Lấy index kèm value (rất hữu ích trong vòng lặp)
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
# Output:
# 0: apple
# 1: banana
# 2: cherry

# zip() - Ghép nhiều list lại
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# ==============================================================================
# 11. LIST UNPACKING
# ==============================================================================

# Unpacking cơ bản
fruits = ["apple", "banana", "cherry"]
a, b, c = fruits
print(f"a={a}, b={b}, c={c}")

# Unpacking với * (extended unpacking)
numbers = [1, 2, 3, 4, 5]
first, *middle, last = numbers
print(f"first={first}, middle={middle}, last={last}")
# first=1, middle=[2, 3, 4], last=5

# Hoán đổi giá trị (không cần temp variable như PHP)
a, b = 1, 2
a, b = b, a
print(f"Sau hoán đổi: a={a}, b={b}")  # a=2, b=1

# ==============================================================================
# 12. NESTED LIST (LIST LỒNG NHAU - MẢNG 2 CHIỀU)
# ==============================================================================

# Tạo matrix 3x3
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Truy cập phần tử
print(f"Phần tử [1][2]: {matrix[1][2]}")  # 6

# Duyệt matrix
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()  # Xuống dòng

# ==============================================================================
# 📝 TÓM TẮT SO SÁNH PHP vs PYTHON LIST
# ==============================================================================
"""
| PHP                          | Python                        |
|------------------------------|-------------------------------|
| $arr = []                    | arr = []                      |
| $arr[] = 1                   | arr.append(1)                 |
| count($arr)                  | len(arr)                      |
| in_array($val, $arr)         | val in arr                    |
| array_push($arr, 1, 2)       | arr.extend([1, 2])            |
| array_pop($arr)              | arr.pop()                     |
| array_shift($arr)            | arr.pop(0)                    |
| array_unshift($arr, $val)    | arr.insert(0, val)            |
| array_merge($a, $b)          | a + b hoặc a.extend(b)        |
| array_slice($arr, 2, 3)      | arr[2:5]                      |
| array_reverse($arr)          | arr[::-1] hoặc reversed(arr)  |
| array_search($val, $arr)     | arr.index(val)                |
| sort($arr)                   | arr.sort()                    |
| array_sum($arr)              | sum(arr)                      |
| array_unique($arr)           | list(set(arr))                |
| array_filter($arr)           | [x for x in arr if x]         |
| array_map($fn, $arr)         | list(map(fn, arr))            |

⭐ Điểm đặc biệt của Python:
- Negative indexing: arr[-1]
- Slicing mạnh mẽ: arr[start:end:step]
- List comprehension (sẽ học ở bài sau)
- Unpacking linh hoạt
"""

# ==============================================================================
# 🎯 CHẠY THỬ
# ==============================================================================

if __name__ == "__main__":
    print("\n" + "="*50)
    print("🎯 VÍ DỤ TỔNG HỢP")
    print("="*50)
    
    # Tạo danh sách sinh viên
    students = ["Alice", "Bob", "Charlie", "David", "Eve"]
    
    print(f"\nDanh sách ban đầu: {students}")
    print(f"Số sinh viên: {len(students)}")
    print(f"Sinh viên đầu tiên: {students[0]}")
    print(f"Sinh viên cuối: {students[-1]}")
    print(f"3 sinh viên đầu: {students[:3]}")
    
    # Thêm sinh viên mới
    students.append("Frank")
    print(f"\nSau khi thêm Frank: {students}")
    
    # Xóa sinh viên
    students.remove("Charlie")
    print(f"Sau khi xóa Charlie: {students}")
    
    # Sắp xếp
    students.sort()
    print(f"Sau khi sắp xếp: {students}")
    
    # Kiểm tra
    print(f"\n'Alice' có trong lớp? {'Alice' in students}")
    print(f"'Charlie' có trong lớp? {'Charlie' in students}")
    
    print("\n✅ Hoàn thành bài học về List!")
