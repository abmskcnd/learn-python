# ==============================================================================
# 📚 PYTHON SETS - Tập Hợp Unique
# ==============================================================================
# Dành cho PHP Developer chuyển sang Python
# ==============================================================================

"""
🔄 SET LÀ GÌ?

Set là collection chứa các phần tử UNIQUE (không trùng lặp) và KHÔNG CÓ THỨ TỰ.
PHP không có kiểu dữ liệu Set native, gần nhất là array_unique().

⭐ ĐẶC ĐIỂM:
- Không có phần tử trùng lặp
- Không có index (không thể truy cập bằng [])
- Không có thứ tự (unordered)
- Phần tử phải immutable (string, number, tuple)
- Có thể thêm/xóa phần tử (mutable)

⭐ KHI NÀO DÙNG SET?
- Loại bỏ duplicate
- Kiểm tra membership nhanh (x in set)
- Các phép toán tập hợp (union, intersection, difference)
"""

# ==============================================================================
# 1. KHỞI TẠO SET
# ==============================================================================

# Cách 1: Dùng {} với các phần tử
fruits = {'apple', 'banana', 'cherry'}
print(f"Fruits set: {fruits}")
print(f"Type: {type(fruits)}")  # <class 'set'>

# Cách 2: Dùng set() constructor
numbers = set([1, 2, 3, 4, 5])
print(f"Numbers set: {numbers}")

# Cách 3: Từ string (mỗi ký tự là 1 phần tử)
chars = set('hello')
print(f"Chars từ 'hello': {chars}")  # {'h', 'e', 'l', 'o'} - chỉ 1 'l'

# Cách 4: Set rỗng - ⚠️ PHẢI DÙNG set(), KHÔNG DÙNG {}
empty_set = set()        # ✅ Đúng
# empty_set = {}         # ❌ SAI - đây là dict rỗng!

print(f"Empty set type: {type(empty_set)}")

# ⚠️ Set tự động loại bỏ duplicate
numbers = {1, 2, 2, 3, 3, 3, 4, 5}
print(f"Set loại bỏ duplicate: {numbers}")  # {1, 2, 3, 4, 5}

# ⚠️ Phần tử phải immutable
# invalid = {[1, 2], [3, 4]}  # TypeError: unhashable type: 'list'

# ✅ Nhưng có thể chứa tuple
valid_set = {(1, 2), (3, 4), 'text', 42}
print(f"Set với tuple: {valid_set}")

# ==============================================================================
# 2. THÊM PHẦN TỬ
# ==============================================================================

fruits = {'apple', 'banana'}

# add() - Thêm 1 phần tử
fruits.add('cherry')
print(f"Sau add: {fruits}")

# Thêm phần tử đã tồn tại - không có gì thay đổi
fruits.add('apple')
print(f"Thêm duplicate: {fruits}")  # Vẫn như cũ

# update() - Thêm nhiều phần tử từ iterable
fruits.update(['date', 'elderberry'])
print(f"Sau update list: {fruits}")

# update() với nhiều iterable
fruits.update(['fig'], {'grape'}, ('kiwi',))
print(f"Sau update nhiều: {fruits}")

# ==============================================================================
# 3. XÓA PHẦN TỬ
# ==============================================================================

fruits = {'apple', 'banana', 'cherry', 'date'}

# remove() - Xóa phần tử (raise KeyError nếu không tồn tại)
fruits.remove('banana')
print(f"Sau remove: {fruits}")

# ⚠️ remove() với phần tử không tồn tại sẽ lỗi
# fruits.remove('grape')  # KeyError: 'grape'

# discard() - Xóa phần tử (KHÔNG lỗi nếu không tồn tại) - AN TOÀN HƠN
fruits.discard('cherry')
fruits.discard('grape')  # Không lỗi
print(f"Sau discard: {fruits}")

# pop() - Xóa và trả về phần tử ngẫu nhiên (vì set không có thứ tự)
removed = fruits.pop()
print(f"Đã xóa (random): {removed}")
print(f"Sau pop: {fruits}")

# clear() - Xóa tất cả
fruits_copy = fruits.copy()
fruits_copy.clear()
print(f"Sau clear: {fruits_copy}")  # set()

# del - Xóa cả set
# del fruits  # Xóa biến fruits

# ==============================================================================
# 4. KIỂM TRA PHẦN TỬ (MEMBERSHIP)
# ==============================================================================

"""
⭐ Set có tốc độ kiểm tra membership NHANH NHẤT: O(1)
   List/Tuple: O(n) - chậm hơn nhiều với dữ liệu lớn
"""

fruits = {'apple', 'banana', 'cherry', 'date', 'elderberry'}

# in operator
print(f"'apple' có trong set? {'apple' in fruits}")      # True
print(f"'grape' có trong set? {'grape' in fruits}")      # False

# not in operator
print(f"'grape' không có? {'grape' not in fruits}")      # True

# Benchmark: Set vs List
import time

# Tạo dữ liệu lớn
large_list = list(range(100000))
large_set = set(range(100000))

# Tìm kiếm trong list
start = time.time()
result = 99999 in large_list
list_time = time.time() - start

# Tìm kiếm trong set
start = time.time()
result = 99999 in large_set
set_time = time.time() - start

print(f"\n⚡ Performance:")
print(f"List: {list_time:.6f}s")
print(f"Set:  {set_time:.6f}s")
print(f"Set nhanh hơn: {list_time/set_time:.0f}x")

# ==============================================================================
# 5. PHÉP TOÁN TẬP HỢP (SET OPERATIONS)
# ==============================================================================

"""
Đây là tính năng mạnh nhất của Set!
PHP không có built-in, phải dùng array_intersect, array_diff, etc.
"""

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print(f"\nSet A: {A}")
print(f"Set B: {B}")

# 1. UNION (Hợp) - Tất cả phần tử từ cả 2 set
union1 = A | B
union2 = A.union(B)
print(f"A | B (union): {union1}")  # {1, 2, 3, 4, 5, 6, 7, 8}

# 2. INTERSECTION (Giao) - Phần tử chung
intersection1 = A & B
intersection2 = A.intersection(B)
print(f"A & B (intersection): {intersection1}")  # {4, 5}

# 3. DIFFERENCE (Hiệu) - Phần tử trong A nhưng không trong B
difference1 = A - B
difference2 = A.difference(B)
print(f"A - B (difference): {difference1}")  # {1, 2, 3}

# 4. SYMMETRIC DIFFERENCE (Hiệu đối xứng) - Phần tử trong A hoặc B nhưng không cả 2
sym_diff1 = A ^ B
sym_diff2 = A.symmetric_difference(B)
print(f"A ^ B (symmetric_difference): {sym_diff1}")  # {1, 2, 3, 6, 7, 8}

"""
Hình ảnh minh họa:
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

Union (A | B):              {1, 2, 3, 4, 5, 6, 7, 8}
Intersection (A & B):       {4, 5}
Difference (A - B):         {1, 2, 3}
Difference (B - A):         {6, 7, 8}
Symmetric Difference:       {1, 2, 3, 6, 7, 8}
"""

# ==============================================================================
# 6. CẬP NHẬT SET VỚI CÁC PHÉP TOÁN
# ==============================================================================

"""
Các method kết thúc bằng _update sẽ modify set tại chỗ
"""

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

# Union update (|=)
A_copy = A.copy()
A_copy |= B
print(f"\nA |= B: {A_copy}")  # {1, 2, 3, 4, 5, 6, 7, 8}

# Intersection update (&=)
A_copy = A.copy()
A_copy &= B
print(f"A &= B: {A_copy}")  # {4, 5}

# Difference update (-=)
A_copy = A.copy()
A_copy -= B
print(f"A -= B: {A_copy}")  # {1, 2, 3}

# Symmetric difference update (^=)
A_copy = A.copy()
A_copy ^= B
print(f"A ^= B: {A_copy}")  # {1, 2, 3, 6, 7, 8}

# ==============================================================================
# 7. QUAN HỆ TẬP HỢP
# ==============================================================================

A = {1, 2, 3}
B = {1, 2, 3, 4, 5}
C = {1, 2, 3}
D = {4, 5, 6}

# issubset() - A là con của B?
print(f"\n{A} là subset của {B}? {A.issubset(B)}")  # True
print(f"Hoặc dùng <=: {A <= B}")  # True

# issuperset() - B chứa A?
print(f"{B} là superset của {A}? {B.issuperset(A)}")  # True
print(f"Hoặc dùng >=: {B >= A}")  # True

# isdisjoint() - A và D không có phần tử chung?
print(f"{A} và {D} rời nhau? {A.isdisjoint(D)}")  # True

# So sánh bằng
print(f"{A} == {C}? {A == C}")  # True

# Proper subset/superset (< và >)
print(f"{A} < {B}? {A < B}")  # True (A là con thực sự của B)
print(f"{A} < {C}? {A < C}")  # False (bằng nhau)

# ==============================================================================
# 8. DUYỆT SET
# ==============================================================================

fruits = {'apple', 'banana', 'cherry', 'date'}

print("\nDuyệt set:")
for fruit in fruits:
    print(f"  - {fruit}")

# ⚠️ Không có index vì set unordered
# fruits[0]  # TypeError: 'set' object is not subscriptable

# Duyệt với enumerate (nhưng thứ tự không đảm bảo)
print("\nDuyệt với enumerate:")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")

# ==============================================================================
# 9. CHUYỂN ĐỔI KIỂU DỮ LIỆU
# ==============================================================================

# List → Set (loại bỏ duplicate)
numbers_list = [1, 2, 2, 3, 3, 3, 4, 5]
numbers_set = set(numbers_list)
print(f"\nList → Set: {numbers_set}")  # {1, 2, 3, 4, 5}

# Set → List (nếu cần index)
back_to_list = list(numbers_set)
print(f"Set → List: {back_to_list}")

# Set → Sorted List
sorted_list = sorted(numbers_set)
print(f"Set → Sorted List: {sorted_list}")

# String → Set (unique characters)
text = "hello world"
unique_chars = set(text)
print(f"Unique chars: {unique_chars}")

# ==============================================================================
# 10. FROZEN SET (IMMUTABLE SET)
# ==============================================================================

"""
frozenset là set immutable (không thể thay đổi)
Có thể làm dictionary key hoặc phần tử của set khác
"""

# Tạo frozenset
frozen = frozenset([1, 2, 3, 4, 5])
print(f"\nFrozenset: {frozen}")

# ❌ Không thể thay đổi
# frozen.add(6)        # AttributeError
# frozen.remove(1)     # AttributeError

# ✅ Có thể làm dictionary key
dict_with_frozen_key = {
    frozenset([1, 2]): 'value1',
    frozenset([3, 4]): 'value2'
}
print(f"Dict with frozenset keys: {dict_with_frozen_key}")

# ✅ Có thể là phần tử của set
set_of_sets = {
    frozenset([1, 2]),
    frozenset([3, 4]),
    frozenset([5, 6])
}
print(f"Set of frozensets: {set_of_sets}")

# Các phép toán tập hợp vẫn hoạt động
A = frozenset([1, 2, 3])
B = frozenset([2, 3, 4])
print(f"A | B: {A | B}")
print(f"A & B: {A & B}")

# ==============================================================================
# 11. SET COMPREHENSION
# ==============================================================================

"""
Giống list comprehension nhưng tạo set
"""

# Cơ bản
squares = {x**2 for x in range(1, 6)}
print(f"\nSquares set: {squares}")  # {1, 4, 9, 16, 25}

# Với điều kiện
even_squares = {x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Even squares: {even_squares}")  # {4, 16, 36, 64, 100}

# Loại bỏ duplicate từ list
words = ['apple', 'banana', 'apple', 'cherry', 'banana']
unique_words = {word for word in words}
print(f"Unique words: {unique_words}")

# Chuyển đổi thành uppercase
upper_words = {word.upper() for word in words}
print(f"Upper words: {upper_words}")

# ==============================================================================
# 12. ỨNG DỤNG THỰC TẾ
# ==============================================================================

print("\n" + "="*60)
print("🎯 ỨNG DỤNG THỰC TẾ")
print("="*60)

# 1. Loại bỏ duplicate
print("\n1️⃣ Loại bỏ duplicate:")
emails = [
    'alice@example.com',
    'bob@example.com',
    'alice@example.com',  # duplicate
    'charlie@example.com',
    'bob@example.com'     # duplicate
]
unique_emails = list(set(emails))
print(f"Original: {len(emails)} emails")
print(f"Unique: {len(unique_emails)} emails")

# 2. Tìm phần tử chung (intersection)
print("\n2️⃣ Tìm học sinh học cả 2 môn:")
math_students = {'Alice', 'Bob', 'Charlie', 'David'}
physics_students = {'Bob', 'David', 'Eve', 'Frank'}
both_subjects = math_students & physics_students
print(f"Học cả 2 môn: {both_subjects}")

# 3. Tìm unique visitors
print("\n3️⃣ Tìm unique visitors:")
visitors_day1 = ['user1', 'user2', 'user3', 'user1', 'user2']
visitors_day2 = ['user2', 'user3', 'user4', 'user5']
unique_day1 = set(visitors_day1)
unique_day2 = set(visitors_day2)
all_unique_visitors = unique_day1 | unique_day2
new_visitors_day2 = unique_day2 - unique_day1

print(f"Unique Day 1: {len(unique_day1)}")
print(f"Unique Day 2: {len(unique_day2)}")
print(f"Tất cả unique: {len(all_unique_visitors)}")
print(f"Khách mới Day 2: {new_visitors_day2}")

# 4. Kiểm tra permissions
print("\n4️⃣ Kiểm tra quyền:")
user_permissions = {'read', 'write', 'delete'}
required_permissions = {'read', 'write'}

if required_permissions.issubset(user_permissions):
    print("✅ User có đủ quyền")
else:
    missing = required_permissions - user_permissions
    print(f"❌ Thiếu quyền: {missing}")

# 5. Tìm từ xuất hiện trong cả 2 văn bản
print("\n5️⃣ Từ chung trong 2 văn bản:")
text1 = "hello world python programming"
text2 = "python is great for programming"
words1 = set(text1.split())
words2 = set(text2.split())
common_words = words1 & words2
print(f"Từ chung: {common_words}")

# ==============================================================================
# 📝 TÓM TẮT SO SÁNH PHP vs PYTHON SET
# ==============================================================================

"""
| PHP                              | Python                        |
|----------------------------------|-------------------------------|
| array_unique($arr)               | set(list) hoặc {1,2,3}        |
| in_array($val, $arr)             | val in set (nhanh hơn!)       |
| array_intersect($a, $b)          | a & b hoặc a.intersection(b)  |
| array_diff($a, $b)               | a - b hoặc a.difference(b)    |
| array_merge($a, $b)              | a | b hoặc a.union(b)          |
| count(array_unique($arr))        | len(set)                      |

⭐ Python Set ưu việt hơn PHP:
- Tốc độ membership test: O(1) vs O(n)
- Cú pháp toán học rõ ràng: | & - ^
- Set comprehension
- frozenset cho immutable
- Built-in methods phong phú
"""

# ==============================================================================
# 🎯 CHẠY THỬ
# ==============================================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🎯 VÍ DỤ TỔNG HỢP: PHÂN TÍCH TAGS")
    print("="*60)
    
    # Giả sử có 3 bài viết với tags
    post1_tags = {'python', 'programming', 'tutorial', 'beginner'}
    post2_tags = {'python', 'web', 'django', 'tutorial'}
    post3_tags = {'javascript', 'web', 'frontend', 'beginner'}
    
    print("\n📝 Tags của từng bài:")
    print(f"Post 1: {post1_tags}")
    print(f"Post 2: {post2_tags}")
    print(f"Post 3: {post3_tags}")
    
    # Tất cả tags unique
    all_tags = post1_tags | post2_tags | post3_tags
    print(f"\n📊 Tất cả tags unique: {all_tags}")
    print(f"Tổng số tags: {len(all_tags)}")
    
    # Tags xuất hiện trong cả 3 bài
    common_all = post1_tags & post2_tags & post3_tags
    print(f"\n🎯 Tags chung cả 3 bài: {common_all}")
    
    # Tags chung giữa post1 và post2
    common_12 = post1_tags & post2_tags
    print(f"🎯 Tags chung post1 & post2: {common_12}")
    
    # Tags chỉ có trong post1
    only_post1 = post1_tags - post2_tags - post3_tags
    print(f"\n⭐ Tags chỉ có post1: {only_post1}")
    
    # Tags liên quan đến web development
    web_tags = {'web', 'frontend', 'backend', 'django', 'flask'}
    web_posts = []
    
    for i, tags in enumerate([post1_tags, post2_tags, post3_tags], 1):
        if not tags.isdisjoint(web_tags):
            web_posts.append(i)
    
    print(f"\n🌐 Bài viết về web development: {web_posts}")
    
    print("\n✅ Hoàn thành bài học về Set!")
