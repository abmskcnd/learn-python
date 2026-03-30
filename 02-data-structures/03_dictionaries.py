# ==============================================================================
# 📚 PYTHON DICTIONARIES - Associative Array trong PHP
# ==============================================================================
# Dành cho PHP Developer chuyển sang Python
# ==============================================================================

"""
🔄 SO SÁNH PHP vs PYTHON:

PHP Associative Array:
    $user = [
        'name' => 'Alice',
        'age' => 25,
        'email' => 'alice@example.com'
    ];
    
Python Dictionary:
    user = {
        'name': 'Alice',
        'age': 25,
        'email': 'alice@example.com'
    }

⭐ KHÁC BIỆT CHÍNH:
- PHP dùng dấu =>
- Python dùng dấu :
- PHP dùng [], Python dùng {}
"""

# ==============================================================================
# 1. KHỞI TẠO DICTIONARY
# ==============================================================================

# Cách 1: Dùng {} với key:value
user = {
    'name': 'Alice',
    'age': 25,
    'email': 'alice@example.com'
}
print(f"User dict: {user}")

# Cách 2: Dùng dict() constructor
user2 = dict(name='Bob', age=30, email='bob@example.com')
print(f"User2 dict: {user2}")

# Cách 3: Từ list of tuples
pairs = [('name', 'Charlie'), ('age', 35), ('email', 'charlie@example.com')]
user3 = dict(pairs)
print(f"User3 dict: {user3}")

# Cách 4: Dict comprehension (sẽ học kỹ sau)
squares = {x: x**2 for x in range(1, 6)}
print(f"Squares: {squares}")  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Cách 5: Dictionary rỗng
empty_dict = {}
empty_dict2 = dict()

# Cách 6: Từ 2 list (keys và values)
keys = ['name', 'age', 'email']
values = ['David', 40, 'david@example.com']
user4 = dict(zip(keys, values))
print(f"User4 dict: {user4}")

# ==============================================================================
# 2. CÁC LOẠI KEY
# ==============================================================================

"""
⚠️ QUAN TRỌNG: 
Key phải là kiểu IMMUTABLE (string, number, tuple)
Key KHÔNG THỂ là list, dict, hoặc set (vì chúng mutable)
"""

# ✅ Các kiểu key hợp lệ
valid_dict = {
    'string_key': 'value',          # String key
    42: 'numeric key',               # Integer key
    3.14: 'float key',               # Float key
    (1, 2): 'tuple key',             # Tuple key
    True: 'boolean key'              # Boolean key
}
print(f"Valid keys: {valid_dict}")

# ⚠️ Lưu ý: True == 1 và False == 0 trong dict
weird = {True: 'first', 1: 'second'}
print(f"Weird dict: {weird}")  # {True: 'second'} - 1 ghi đè True

# ❌ Key không hợp lệ (sẽ raise TypeError)
# invalid = {[1, 2]: 'value'}     # TypeError: unhashable type: 'list'
# invalid = {{'a': 1}: 'value'}   # TypeError: unhashable type: 'dict'

# Value có thể là bất kỳ kiểu nào
mixed_values = {
    'string': 'text',
    'number': 42,
    'list': [1, 2, 3],
    'dict': {'nested': 'dict'},
    'tuple': (1, 2),
    'none': None
}

# ==============================================================================
# 3. TRUY CẬP PHẦN TỬ
# ==============================================================================

user = {
    'name': 'Alice',
    'age': 25,
    'email': 'alice@example.com',
    'city': 'Hanoi'
}

# Cách 1: Dùng [key] - giống PHP
print(f"Name: {user['name']}")  # Alice
print(f"Age: {user['age']}")    # 25

# ⚠️ Nếu key không tồn tại sẽ raise KeyError
# print(user['phone'])  # KeyError: 'phone'

# Cách 2: Dùng get() - AN TOÀN HƠN (khuyến nghị)
print(f"Name: {user.get('name')}")        # Alice
print(f"Phone: {user.get('phone')}")      # None (không raise error)
print(f"Phone: {user.get('phone', 'N/A')}")  # N/A (giá trị mặc định)

"""
PHP tương đương:
    $user['name']                    // Giống Python []
    $user['phone'] ?? 'N/A'          // Giống Python get()
    isset($user['phone'])            // Giống Python 'phone' in user
"""

# ==============================================================================
# 4. THÊM/SỬA PHẦN TỬ
# ==============================================================================

user = {'name': 'Alice', 'age': 25}

# Thêm key mới
user['email'] = 'alice@example.com'
user['city'] = 'Hanoi'
print(f"Sau khi thêm: {user}")

# Sửa giá trị
user['age'] = 26
print(f"Sau khi sửa age: {user}")

# update() - Thêm/cập nhật nhiều key cùng lúc (PHP: array_merge)
user.update({'phone': '0123456789', 'age': 27})
print(f"Sau update(): {user}")

# update() với keyword arguments
user.update(salary=50000, department='IT')
print(f"Sau update với kwargs: {user}")

# Merge 2 dict bằng | operator (Python 3.9+)
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
merged = dict1 | dict2
print(f"Merged dict: {merged}")

# Update in-place với |= (Python 3.9+)
dict1 |= dict2
print(f"Dict1 sau |=: {dict1}")

# ==============================================================================
# 5. XÓA PHẦN TỬ
# ==============================================================================

user = {
    'name': 'Alice',
    'age': 25,
    'email': 'alice@example.com',
    'phone': '0123456789'
}

# pop() - Xóa và trả về giá trị (PHP: unset, nhưng có return)
email = user.pop('email')
print(f"Đã xóa email: {email}")
print(f"User sau pop: {user}")

# pop() với default value nếu key không tồn tại
address = user.pop('address', 'No address')
print(f"Address: {address}")  # No address

# popitem() - Xóa và trả về cặp (key, value) cuối cùng
last_item = user.popitem()
print(f"Item cuối bị xóa: {last_item}")
print(f"User sau popitem: {user}")

# del - Xóa key cụ thể (PHP: unset)
del user['age']
print(f"Sau del: {user}")

# clear() - Xóa tất cả
user_copy = user.copy()
user_copy.clear()
print(f"Sau clear: {user_copy}")  # {}

# ==============================================================================
# 6. KIỂM TRA KEY TỒN TẠI
# ==============================================================================

user = {'name': 'Alice', 'age': 25, 'email': 'alice@example.com'}

# Cách 1: Dùng in operator (KHUYẾN NGHỊ)
print(f"'name' có tồn tại? {'name' in user}")      # True
print(f"'phone' có tồn tại? {'phone' in user}")    # False

# Kiểm tra key KHÔNG tồn tại
print(f"'phone' không tồn tại? {'phone' not in user}")  # True

# Cách 2: Dùng get()
if user.get('phone') is not None:
    print("Phone tồn tại")
else:
    print("Phone không tồn tại")

"""
PHP tương đương:
    isset($user['name'])        // Python: 'name' in user
    array_key_exists('name', $user)  // Python: 'name' in user
"""

# ==============================================================================
# 7. CÁC METHODS HỮU ÍCH
# ==============================================================================

user = {
    'name': 'Alice',
    'age': 25,
    'email': 'alice@example.com',
    'city': 'Hanoi'
}

# keys() - Lấy tất cả keys (PHP: array_keys)
keys = user.keys()
print(f"Keys: {list(keys)}")  # ['name', 'age', 'email', 'city']

# values() - Lấy tất cả values (PHP: array_values)
values = user.values()
print(f"Values: {list(values)}")

# items() - Lấy tất cả cặp (key, value)
items = user.items()
print(f"Items: {list(items)}")

"""
⚠️ LƯU Ý: keys(), values(), items() trả về dict_keys, dict_values, dict_items
Đây là VIEW objects, không phải list!
Chúng tự động cập nhật khi dict thay đổi.
"""

# Chuyển thành list nếu cần
keys_list = list(user.keys())
values_list = list(user.values())
items_list = list(user.items())

# ==============================================================================
# 8. DUYỆT DICTIONARY
# ==============================================================================

user = {'name': 'Alice', 'age': 25, 'email': 'alice@example.com'}

print("\n1. Duyệt keys:")
for key in user:  # Mặc định duyệt keys
    print(f"  {key}")

print("\n2. Duyệt keys (explicit):")
for key in user.keys():
    print(f"  {key} = {user[key]}")

print("\n3. Duyệt values:")
for value in user.values():
    print(f"  {value}")

print("\n4. Duyệt items (KHUYẾN NGHỊ):")
for key, value in user.items():
    print(f"  {key} = {value}")

"""
PHP tương đương:
    foreach ($user as $key => $value) {
        echo "$key = $value";
    }
"""

# Duyệt với enumerate nếu cần index
print("\n5. Duyệt với index:")
for index, (key, value) in enumerate(user.items()):
    print(f"  {index}: {key} = {value}")

# ==============================================================================
# 9. NESTED DICTIONARY (DICT LỒNG NHAU)
# ==============================================================================

"""
Giống như nested array trong PHP
"""

users = {
    'user1': {
        'name': 'Alice',
        'age': 25,
        'skills': ['Python', 'PHP', 'JavaScript']
    },
    'user2': {
        'name': 'Bob',
        'age': 30,
        'skills': ['Java', 'C++']
    }
}

# Truy cập nested data
print(f"\nUser1 name: {users['user1']['name']}")
print(f"User1 skills: {users['user1']['skills']}")
print(f"User1 skill đầu tiên: {users['user1']['skills'][0]}")

# Truy cập an toàn với get()
print(f"User3 name: {users.get('user3', {}).get('name', 'N/A')}")

# Duyệt nested dict
print("\n📋 Danh sách users:")
for user_id, user_info in users.items():
    print(f"\n{user_id}:")
    print(f"  Name: {user_info['name']}")
    print(f"  Age: {user_info['age']}")
    print(f"  Skills: {', '.join(user_info['skills'])}")

# ==============================================================================
# 10. COPY DICTIONARY
# ==============================================================================

original = {'name': 'Alice', 'age': 25}

# ⚠️ Assignment là REFERENCE, không phải copy!
reference = original
reference['age'] = 30
print(f"Original bị thay đổi: {original}")  # {'name': 'Alice', 'age': 30}

# ✅ COPY đúng cách
original = {'name': 'Alice', 'age': 25}

# Cách 1: copy() method (shallow copy)
copy1 = original.copy()

# Cách 2: dict() constructor
copy2 = dict(original)

# Cách 3: Dict comprehension
copy3 = {k: v for k, v in original.items()}

copy1['age'] = 99
print(f"Original không đổi: {original}")  # {'name': 'Alice', 'age': 25}
print(f"Copy đã đổi: {copy1}")            # {'name': 'Alice', 'age': 99}

# ⚠️ Shallow copy với nested dict
nested = {'user': {'name': 'Alice', 'age': 25}}
shallow = nested.copy()
shallow['user']['age'] = 99
print(f"Nested original BỊ ẢNH HƯỞNG: {nested}")  # age = 99

# ✅ Deep copy cho nested dict
import copy as cp
nested = {'user': {'name': 'Alice', 'age': 25}}
deep = cp.deepcopy(nested)
deep['user']['age'] = 99
print(f"Nested original KHÔNG đổi: {nested}")  # age = 25

# ==============================================================================
# 11. SETDEFAULT() - ĐẶC BIỆT
# ==============================================================================

"""
setdefault() rất hữu ích khi xử lý data!
Nếu key tồn tại: trả về value
Nếu key không tồn tại: set key = default và trả về default
"""

user = {'name': 'Alice'}

# Key đã tồn tại
name = user.setdefault('name', 'Unknown')
print(f"Name: {name}")  # Alice

# Key chưa tồn tại
age = user.setdefault('age', 0)
print(f"Age: {age}")      # 0
print(f"User: {user}")    # {'name': 'Alice', 'age': 0}

# Ứng dụng: Đếm từ
text = "apple banana apple cherry banana apple"
word_count = {}

for word in text.split():
    word_count[word] = word_count.get(word, 0) + 1

print(f"Word count: {word_count}")

# Hoặc dùng setdefault
word_count2 = {}
for word in text.split():
    word_count2.setdefault(word, 0)
    word_count2[word] += 1

print(f"Word count2: {word_count2}")

# ==============================================================================
# 12. DEFAULTDICT (TỪ MODULE COLLECTIONS)
# ==============================================================================

"""
defaultdict tự động tạo giá trị mặc định cho key chưa tồn tại
Rất hữu ích khi xử lý data!
"""

from collections import defaultdict

# defaultdict với int (mặc định 0)
word_count = defaultdict(int)
text = "apple banana apple cherry banana apple"

for word in text.split():
    word_count[word] += 1  # Không cần kiểm tra key tồn tại!

print(f"Word count (defaultdict): {dict(word_count)}")

# defaultdict với list (mặc định [])
groups = defaultdict(list)
students = [
    ('Alice', 'Math'),
    ('Bob', 'Physics'),
    ('Alice', 'Physics'),
    ('Charlie', 'Math'),
    ('Bob', 'Math')
]

for student, subject in students:
    groups[student].append(subject)

print(f"Groups: {dict(groups)}")
# {'Alice': ['Math', 'Physics'], 'Bob': ['Physics', 'Math'], 'Charlie': ['Math']}

# defaultdict với lambda
counter = defaultdict(lambda: 'N/A')
counter['a'] = 1
print(f"Key 'a': {counter['a']}")    # 1
print(f"Key 'b': {counter['b']}")    # N/A (tự động tạo)

# ==============================================================================
# 13. COUNTER (TỪ MODULE COLLECTIONS)
# ==============================================================================

"""
Counter là subclass của dict, chuyên dùng để đếm
"""

from collections import Counter

# Đếm phần tử trong list
fruits = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
fruit_count = Counter(fruits)
print(f"\nFruit count: {fruit_count}")
# Counter({'apple': 3, 'banana': 2, 'cherry': 1})

# Đếm ký tự trong string
text = "hello world"
char_count = Counter(text)
print(f"Char count: {char_count}")

# most_common() - Lấy top N phần tử phổ biến nhất
top_2_fruits = fruit_count.most_common(2)
print(f"Top 2 fruits: {top_2_fruits}")  # [('apple', 3), ('banana', 2)]

# Truy cập như dict bình thường
print(f"Apple count: {fruit_count['apple']}")     # 3
print(f"Grape count: {fruit_count['grape']}")     # 0 (không có nhưng return 0)

# Cộng trừ Counter
c1 = Counter(['a', 'b', 'c', 'a'])
c2 = Counter(['a', 'b', 'd'])
print(f"c1 + c2: {c1 + c2}")  # Counter({'a': 3, 'b': 2, 'c': 1, 'd': 1})
print(f"c1 - c2: {c1 - c2}")  # Counter({'a': 1, 'c': 1})

# ==============================================================================
# 14. ORDEREDDICT (Ít dùng từ Python 3.7+)
# ==============================================================================

"""
⚠️ Từ Python 3.7+, dict mặc định đã giữ thứ tự insert
OrderedDict ít cần thiết hơn, nhưng vẫn có vài tính năng đặc biệt
"""

from collections import OrderedDict

# Dict thường (Python 3.7+) giữ thứ tự
regular_dict = {'z': 1, 'a': 2, 'c': 3}
print(f"Regular dict: {regular_dict}")  # Giữ nguyên thứ tự z, a, c

# OrderedDict có method move_to_end()
ordered = OrderedDict([('a', 1), ('b', 2), ('c', 3)])
ordered.move_to_end('a')  # Di chuyển 'a' xuống cuối
print(f"OrderedDict: {ordered}")  # OrderedDict([('b', 2), ('c', 3), ('a', 1)])

# ==============================================================================
# 15. DICTIONARY COMPREHENSION (RẤT QUAN TRỌNG!)
# ==============================================================================

"""
Giống list comprehension nhưng tạo dict
Rất mạnh và hay dùng trong Python!
"""

# Cơ bản: {key_expr: value_expr for item in iterable}
squares = {x: x**2 for x in range(1, 6)}
print(f"\nSquares: {squares}")  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Với điều kiện
even_squares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Even squares: {even_squares}")  # {2: 4, 4: 16, 6: 36, 8: 64, 10: 100}

# Đảo ngược dict (swap key-value)
original = {'a': 1, 'b': 2, 'c': 3}
reversed_dict = {v: k for k, v in original.items()}
print(f"Reversed: {reversed_dict}")  # {1: 'a', 2: 'b', 3: 'c'}

# Chuyển đổi keys thành uppercase
names = {'alice': 25, 'bob': 30, 'charlie': 35}
upper_names = {k.upper(): v for k, v in names.items()}
print(f"Upper names: {upper_names}")

# Lọc dict
scores = {'Alice': 85, 'Bob': 45, 'Charlie': 90, 'David': 50}
passed = {name: score for name, score in scores.items() if score >= 60}
print(f"Passed: {passed}")  # {'Alice': 85, 'Charlie': 90}

# Từ 2 list
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
name_age = {name: age for name, age in zip(names, ages)}
print(f"Name-Age: {name_age}")

# ==============================================================================
# 📝 TÓM TẮT SO SÁNH PHP vs PYTHON DICT
# ==============================================================================

"""
| PHP                              | Python                        |
|----------------------------------|-------------------------------|
| $arr = ['key' => 'value']        | dict = {'key': 'value'}       |
| $arr['key']                      | dict['key']                   |
| $arr['key'] ?? 'default'         | dict.get('key', 'default')    |
| isset($arr['key'])               | 'key' in dict                 |
| unset($arr['key'])               | del dict['key']               |
| array_keys($arr)                 | dict.keys()                   |
| array_values($arr)               | dict.values()                 |
| array_merge($a, $b)              | {**a, **b} hoặc a | b         |
| foreach ($arr as $k => $v)       | for k, v in dict.items():     |
| array_key_exists($k, $arr)       | k in dict                     |
| count($arr)                      | len(dict)                     |

⭐ Python dict mạnh hơn PHP array ở:
- Dictionary comprehension
- Built-in methods phong phú
- Collections module (Counter, defaultdict, OrderedDict)
- Từ Python 3.7+ giữ thứ tự insert
"""

# ==============================================================================
# 🎯 CHẠY THỬ
# ==============================================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🎯 VÍ DỤ TỔNG HỢP: HỆ THỐNG QUẢN LÝ SINH VIÊN")
    print("="*60)
    
    # Database sinh viên (nested dict)
    students_db = {
        'SV001': {
            'name': 'Nguyễn Văn A',
            'age': 20,
            'major': 'Computer Science',
            'scores': {'Math': 8.5, 'Physics': 9.0, 'Programming': 9.5}
        },
        'SV002': {
            'name': 'Trần Thị B',
            'age': 21,
            'major': 'Computer Science',
            'scores': {'Math': 7.5, 'Physics': 8.0, 'Programming': 8.5}
        },
        'SV003': {
            'name': 'Lê Văn C',
            'age': 22,
            'major': 'Electronics',
            'scores': {'Math': 9.0, 'Physics': 9.5, 'Programming': 8.0}
        }
    }
    
    print("\n📊 Danh sách sinh viên:")
    print("-" * 60)
    for student_id, info in students_db.items():
        avg_score = sum(info['scores'].values()) / len(info['scores'])
        print(f"{student_id}: {info['name']}")
        print(f"  Tuổi: {info['age']}, Ngành: {info['major']}")
        print(f"  Điểm TB: {avg_score:.2f}")
        print()
    
    # Thống kê theo ngành
    major_count = Counter(student['major'] for student in students_db.values())
    print(f"📈 Thống kê theo ngành:")
    for major, count in major_count.items():
        print(f"  {major}: {count} sinh viên")
    
    # Tìm sinh viên có điểm TB cao nhất
    print(f"\n🏆 TOP sinh viên:")
    student_avg = {
        student_id: sum(info['scores'].values()) / len(info['scores'])
        for student_id, info in students_db.items()
    }
    
    top_student_id = max(student_avg, key=student_avg.get)
    top_student = students_db[top_student_id]
    print(f"  {top_student['name']} ({top_student_id})")
    print(f"  Điểm TB: {student_avg[top_student_id]:.2f}")
    
    print("\n✅ Hoàn thành bài học về Dictionary!")
