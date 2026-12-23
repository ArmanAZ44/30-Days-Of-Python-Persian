<div dir="rtl">

# برگه تقلب جامع پایتون (Cheat Sheet)

[→ بازگشت به فهرست دوره](../README.md)

یک مرجع سریع، فشرده و کاربردی برای مرور تمام مباحث مهم دوره **۳۰ روز یادگیری پایتون**.

---

## ۱. انواع داده و متغیرها

</div>

```python
age: int = 24                    # عدد صحیح
pi: float = 3.14                 # عدد اعشاری
z: complex = 1 + 2j              # عدد مختلط
name: str = "آرمان"              # رشته
is_active: bool = True           # بولین (True / False)
nothing: None = None             # مقدار تهی

# تبدیل نوع (Casting)
int("42")      # 42
float("3.5")   # 3.5
str(100)       # "100"
bool(0)        # False
```

<div dir="rtl">

## ۲. رشته‌ها و `f-string`

</div>

```python
text = "  سلام پایتون  "
text.strip()                     # "سلام پایتون"
"Python".lower()                 # "python"
"hello world".title()            # "Hello World"
"a,b,c".split(",")               # ['a', 'b', 'c']
"-".join(["2026", "12", "23"])   # "2026-12-23"
"سلام دنیا".replace("دنیا", "پایتون")

score = 19.456
print(f"نمره: {score:.2f}")       # نمره: 19.46
print(f"متن برعکس: {'abc'[::-1]}") # cba
```

<div dir="rtl">

## ۳. ساختارهای داده

![مقایسه ۴ ساختار داده اصلی پایتون](../assets/data_structures.png)

</div>

```python
# لیست (مرتب، قابل تغییر، دارای تکراری)
nums = [1, 2, 3]
nums.append(4)
nums.extend([5, 6])
nums.pop()          # حذف و برگرداندن آخرین عضو
nums_copy = nums.copy()

# تاپل (مرتب، غیرقابل تغییر)
point = (35.68, 51.38)
lat, lon = point    # Unpacking

# مجموعه (نامرتب، بدون عضو تکراری)
a, b = {1, 2, 3}, {2, 3, 4}
empty_set = set()   # {} یک دیکشنری خالی است!
a | b   # اجتماع: {1, 2, 3, 4}
a & b   # اشتراک: {2, 3}
a - b   # تفاضل: {1}

# دیکشنری (کلید-مقدار، حفظ ترتیب درج از Python 3.7+)
user = {"name": "سارا", "city": "تهران"}
user.get("age", 0)              # دسترسی امن بدون KeyError
merged = user | {"age": 22}     # ادغام در Python 3.9+
for k, v in user.items():
    print(k, v)
```

<div dir="rtl">

## ۴. شرط‌ها و حلقه‌ها

</div>

```python
# شرط
status = "قبول" if score >= 10 else "رد"

# match-case (Python 3.10+)
match status:
    case "قبول":
        print("تبریک!")
    case _:
        print("تلاش دوباره")

# حلقه‌ها
for i, item in enumerate(["a", "b", "c"], start=1):
    print(i, item)

for name, s in zip(["علی", "سارا"], [18, 20]):
    print(f"{name}: {s}")
```

<div dir="rtl">

## ۵. توابع، Comprehension و `lambda`

</div>

```python
def greet(name: str, greeting: str = "سلام") -> str:
    """پیام خوش‌آمدگویی می‌سازد."""
    return f"{greeting} {name}!"

squares = [x ** 2 for x in range(10) if x % 2 == 0]
square_map = {x: x ** 2 for x in range(5)}
double = lambda x: x * 2
```

<div dir="rtl">

## ۶. مدیریت خطا و فایل (UTF-8)

</div>

```python
import json
from pathlib import Path

try:
    content = Path("data.json").read_text(encoding="utf-8")
    data = json.loads(content)
except FileNotFoundError:
    print("فایل پیدا نشد")
except json.JSONDecodeError as exc:
    print(f"JSON نامعتبر: {exc}")

# ذخیره JSON فارسی خوانا
with open("out.json", "w", encoding="utf-8") as f:
    json.dump({"نام": "آرمان"}, f, ensure_ascii=False, indent=2)
```

<div dir="rtl">

## ۷. کلاس و `dataclass`

</div>

```python
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    pages: int
    author: str = "ناشناس"

book = Book("آموزش پایتون", 240)
print(book)
```

<div dir="rtl">

## ۸. Regex کاربردی فارسی

</div>

```python
import re

# استخراج کلمات فارسی
re.findall(r"[\u0600-\u06FF]+", "سلام 123 دنیا")

# اعتبارسنجی موبایل ایران
bool(re.match(r"^(?:\+98|0098|0)?9\d{9}$", "09123456789"))
```

<div dir="rtl">

## ۹. دستورات پرکاربرد ترمینال

</div>

```bash
python3 --version                  # بررسی نسخه پایتون
python3 -m venv .venv              # ساخت محیط مجازی
pip install -r requirements.txt    # نصب وابستگی‌ها
pip freeze > requirements.txt      # ذخیره لیست بسته‌ها
python3 -m http.server 8000        # سرور سریع فایل روی پورت 8000
```

<div dir="rtl">

## ۱۰. ویژگی‌های کلیدی جدید در پایتون ۳.۱۴

![۶ ویژگی شاخص پایتون ۳.۱۴](../assets/python_314_features.png)

</div>

```python
# 1) رشته‌های قالبی (t-strings | PEP 750)
from string.templatelib import Template
tmpl: Template = t"سلام {name}"

# 2) حذف پرانتز در except چندگانه بدون as (PEP 758)
# except TimeoutError, ConnectionRefusedError:
#     ...

# 3) ارزیابی تأخیری Type Hints بدون کوتیشن (PEP 649 / 749)
class Node:
    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next

# 4) تاریخ و زمان ساده‌تر و شناسه‌های مرتب‌شونده
from datetime import date
import uuid
today = date.strptime("2026-12-23", "%Y-%m-%d")
sortable_id = uuid.uuid7()

# 5) فشرده‌سازی Zstandard و کپی/جابه‌جایی با pathlib (PEP 784)
from compression import zstd
packed = zstd.compress(b"hello python 3.14")
```

<div dir="rtl">

## ۱۱. ویژگی‌های کلیدی جدید در پایتون ۳.۱۵.۳

![۶ ویژگی شاخص پایتون ۳.۱۵.۳](../assets/python_315_features.png)

</div>

```python
# 1) واردکردن تنبل ماژول‌ها در سطح بالای فایل (PEP 810)
lazy import json
lazy from pathlib import Path

# 2) دیکشنری تغییرناپذیر و قابل هش (PEP 814)
cfg = frozendict({"lang": "fa", "version": "3.15.3"})

# 3) نشانه یکتا به‌جای object() (PEP 661)
MISSING = sentinel("MISSING")

# 4) Unpacking در Comprehensionها (PEP 798)
flat = [*row for row in [[1, 2], [3, 4]]]      # [1, 2, 3, 4]
merged = {**d for d in [{"a": 1}, {"b": 2}]}   # {'a': 1, 'b': 2}

# 5) UTF-8 پیش‌فرض در همه سیستم‌ها (PEP 686)
# text = open("persian.txt").read()  # بدون نیاز به encoding در 3.15+

# 6) پروفایلر آماری Tachyon (PEP 799)
# python3 -m profiling.sampling run app.py
# python3 -m profiling.sampling attach <PID> --live
```

<div dir="rtl">

---

[→ بازگشت به فهرست دوره](../README.md)

</div>
