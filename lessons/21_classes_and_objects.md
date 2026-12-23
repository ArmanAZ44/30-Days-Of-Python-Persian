<div align="center">
  <img src="../assets/lesson_banner.png" alt="۳۰ روز یادگیری پایتون" width="100%" />
  <h1>روز 21: کلاس‌ها، اشیاء و شیءگرایی (OOP)</h1>
  <p><sub>نسخه فارسی بهبودیافته بر پایه <a href="https://github.com/Asabeneh/30-Days-Of-Python">30-Days-Of-Python</a> اثر Asabeneh Yetayeh · به‌روزرسانی‌شده برای Python 3.15.3</sub></p>
</div>

<div align="center" dir="rtl">

[→ روز 20: مدیریت بسته‌ها با pip](./20_python_package_manager.md) · [🏠 فهرست دوره](../README.md) · [روز 22: وب اسکرپینگ (Web Scraping) ←](./22_web_scraping.md)

</div>

---

<div dir="rtl">

## فهرست مطالب این درس

- [کلاس‌ها و اشیاء](#کلاسها-و-اشیاء)
  - [ایجاد یک کلاس](#ایجاد-یک-کلاس)
  - [ایجاد یک شیء](#ایجاد-یک-شیء)
  - [سازنده کلاس](#سازنده-کلاس)
  - [متدهای شیء](#متدهای-شیء)
  - [متدهای پیش‌فرض شیء](#متدهای-پیشفرض-شیء)
  - [متدی برای تغییر مقادیر پیش‌فرض کلاس](#متدی-برای-تغییر-مقادیر-پیشفرض-کلاس)
  - [ارث‌بری (Inheritance)](#ارثبری-inheritance)
  - [بازنویسی (Overriding) متد والد](#بازنویسی-overriding-متد-والد)
- [💻 تمرین‌ها: روز ۲۱](#تمرینها-روز-۲۱)
  - [تمرین‌ها: سطح ۱](#تمرینها-سطح-۱)
  - [تمرین‌ها: سطح ۲](#تمرینها-سطح-۲)

</div>

---

<div dir="rtl">

## کلاس‌ها و اشیاء

پایتون یک زبان برنامه‌نویسی شیءگرا است. همه‌چیز در پایتون یک شیء (object) است و خصوصیات (properties) و متدهای (methods) خود را دارد. یک عدد، رشته، لیست، دیکشنری، تاپل، مجموعه و غیره که در یک برنامه استفاده می‌شود، یک شیء از کلاس داخلی مربوط به خود است. ما کلاس را برای ایجاد یک شیء می‌سازیم؛ کلاس مانند یک «طرح اولیه» (blueprint) برای ساخت اشیاء است. برای ایجاد یک شیء، کلاس را نمونه‌سازی (instantiate) می‌کنیم. کلاس، صفات (attributes) و رفتار (behavior) شیء را تعریف می‌کند و شیء نماینده واقعی آن کلاس است.

![کلاس، شیء و ۴ ستون برنامه‌نویسی شیءگرا](../assets/oop_concepts.png)

ما از همان ابتدای این دوره، حتی بدون نام بردن مستقیم، با کلاس‌ها و اشیاء کار کرده‌ایم. بیایید بررسی کنیم که آیا همه‌چیز در پایتون از یک کلاس ساخته شده است یا نه:

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> num = 10
>>> type(num)
<class 'int'>
>>> string = 'string'
>>> type(string)
<class 'str'>
>>> boolean = True
>>> type(boolean)
<class 'bool'>
>>> lst = []
>>> type(lst)
<class 'list'>
>>> tpl = ()
>>> type(tpl)
<class 'tuple'>
>>> set1 = set()
>>> type(set1)
<class 'set'>
>>> dct = {}
>>> type(dct)
<class 'dict'>
```

<div dir="rtl">

### ایجاد یک کلاس

برای ایجاد یک کلاس، به کلمه کلیدی **class** و سپس نام کلاس و یک دو نقطه نیاز داریم. نام کلاس باید به صورت **CamelCase** باشد.

</div>

```sh
# syntax
class ClassName:
  code goes here
```

<div dir="rtl">

**مثال:**

</div>

```py
class Person:
  pass
print(Person)
```

```sh
<__main__.Person object at 0x10804e510>
```

<div dir="rtl">

### ایجاد یک شیء

ما می‌توانیم با فراخوانی کلاس، یک شیء ایجاد کنیم.

</div>

```py
p = Person()
print(p)
```

<div dir="rtl">

### سازنده کلاس

در مثال‌های بالا، ما یک شیء از کلاس Person ایجاد کرده‌ایم. با این حال، یک کلاس بدون سازنده (constructor) در کاربردهای واقعی چندان مفید نیست. بیایید از تابع سازنده استفاده کنیم تا کلاس خود را مفیدتر کنیم. مانند تابع سازنده در جاوا یا جاوا اسکریپت، پایتون نیز یک تابع سازنده داخلی به نام `__init__()` دارد. تابع سازنده `__init__` دارای پارامتر self است که یک ارجاع به نمونه فعلی کلاس است.
**مثال‌ها:**

</div>

```py
class Person:
      def __init__ (self, name):
        # self allows to attach parameter to the class
          self.name =name

p = Person('Asabeneh')
print(p.name)
print(p)
```

```sh
# output
Asabeneh
<__main__.Person object at 0x2abf46907e80>
```

<div dir="rtl">

بیایید پارامترهای بیشتری به تابع سازنده اضافه کنیم.

</div>

```py
class Person:
      def __init__(self, firstname, lastname, age, country, city):
          self.firstname = firstname
          self.lastname = lastname
          self.age = age
          self.country = country
          self.city = city

p = Person('Asabeneh', 'Yetayeh', 250, 'Finland', 'Helsinki')
print(p.firstname)
print(p.lastname)
print(p.age)
print(p.country)
print(p.city)
```

```sh
# output
Asabeneh
Yetayeh
250
Finland
Helsinki
```

<div dir="rtl">

### متدهای شیء

اشیاء می‌توانند متد داشته باشند. متدها توابعی هستند که به شیء تعلق دارند.

**مثال:**

</div>

```py
class Person:
      def __init__(self, firstname, lastname, age, country, city):
          self.firstname = firstname
          self.lastname = lastname
          self.age = age
          self.country = country
          self.city = city
      def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}'

p = Person('Asabeneh', 'Yetayeh', 250, 'Finland', 'Helsinki')
print(p.person_info())
```

```sh
# output
Asabeneh Yetayeh is 250 years old. He lives in Helsinki, Finland
```

<div dir="rtl">

### متدهای پیش‌فرض شیء

گاهی اوقات، ممکن است بخواهید برای متدهای شیء خود مقادیر پیش‌فرض داشته باشید. اگر در سازنده، برای پارامترها مقادیر پیش‌فرض تعیین کنیم، می‌توانیم از بروز خطا هنگام فراخوانی یا نمونه‌سازی کلاس بدون پارامتر جلوگیری کنیم. بیایید ببینیم چگونه به نظر می‌رسد:

**مثال:**

</div>

```py
class Person:
      def __init__(self, firstname='Asabeneh', lastname='Yetayeh', age=250, country='Finland', city='Helsinki'):
          self.firstname = firstname
          self.lastname = lastname
          self.age = age
          self.country = country
          self.city = city

      def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}.'

p1 = Person()
print(p1.person_info())
p2 = Person('John', 'Doe', 30, 'Nomanland', 'Noman city')
print(p2.person_info())
```

```sh
# output
Asabeneh Yetayeh is 250 years old. He lives in Helsinki, Finland.
John Doe is 30 years old. He lives in Noman city, Nomanland.
```

<div dir="rtl">

### متدی برای تغییر مقادیر پیش‌فرض کلاس

در مثال زیر، در کلاس Person، تمام پارامترهای سازنده دارای مقادیر پیش‌فرض هستند. علاوه بر این، ما یک پارامتر skills داریم که می‌توانیم با استفاده از یک متد به آن دسترسی پیدا کنیم. بیایید متد add_skill را برای افزودن مهارت‌ها به لیست skills ایجاد کنیم.

</div>

```py
class Person:
      def __init__(self, firstname='Asabeneh', lastname='Yetayeh', age=250, country='Finland', city='Helsinki'):
          self.firstname = firstname
          self.lastname = lastname
          self.age = age
          self.country = country
          self.city = city
          self.skills = []

      def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}.'
      def add_skill(self, skill):
          self.skills.append(skill)

p1 = Person()
print(p1.person_info())
p1.add_skill('HTML')
p1.add_skill('CSS')
p1.add_skill('JavaScript')
p2 = Person('John', 'Doe', 30, 'Nomanland', 'Noman city')
print(p2.person_info())
print(p1.skills)
print(p2.skills)
```

```sh
# output
Asabeneh Yetayeh is 250 years old. He lives in Helsinki, Finland.
John Doe is 30 years old. He lives in Noman city, Nomanland.
['HTML', 'CSS', 'JavaScript']
[]
```

<div dir="rtl">

### ارث‌بری (Inheritance)

با استفاده از ارث‌بری می‌توانیم از کدهای کلاس والد مجدداً استفاده کنیم. ارث‌بری به ما این امکان را می‌دهد که کلاسی را تعریف کنیم که تمام متدها و خصوصیات را از کلاس والد به ارث ببرد. کلاس والد یا سوپرکلاس یا کلاس پایه، کلاسی است که تمام متدها و خصوصیات را ارائه می‌دهد. کلاس فرزند کلاسی است که از کلاس دیگری یا کلاس والد ارث می‌برد.
بیایید با ارث‌بری از کلاس Person، یک کلاس Student ایجاد کنیم.

</div>

```py
class Student(Person):
    pass

s1 = Student('Eyob', 'Yetayeh', 30, 'Finland', 'Helsinki')
s2 = Student('Lidiya', 'Teklemariam', 28, 'Finland', 'Espoo')
print(s1.person_info())
s1.add_skill('JavaScript')
s1.add_skill('React')
s1.add_skill('Python')
print(s1.skills)

print(s2.person_info())
s2.add_skill('Organizing')
s2.add_skill('Marketing')
s2.add_skill('Digital Marketing')
print(s2.skills)

```

```sh
output
Eyob Yetayeh is 30 years old. He lives in Helsinki, Finland.
['JavaScript', 'React', 'Python']
Lidiya Teklemariam is 28 years old. He lives in Espoo, Finland.
['Organizing', 'Marketing', 'Digital Marketing']
```

<div dir="rtl">

ما در کلاس فرزند، سازنده `__init__()` را فراخوانی نکردیم. اگر آن را فراخوانی نکنیم، همچنان می‌توانیم به تمام خصوصیات از کلاس والد دسترسی داشته باشیم. اما اگر سازنده را فراخوانی کنیم، می‌توانیم با فراخوانی _super_ به خصوصیات والد دسترسی پیدا کنیم.
ما می‌توانیم یک متد جدید به کلاس فرزند اضافه کنیم یا می‌توانیم متدهای کلاس والد را با ایجاد متدی با همان نام در کلاس فرزند، بازنویسی (override) کنیم. وقتی تابع `__init__()` را اضافه می‌کنیم، کلاس فرزند دیگر تابع `__init__()` والد را به ارث نخواهد برد.

### بازنویسی (Overriding) متد والد

</div>

```py
class Student(Person):
    def __init__ (self, firstname='Asabeneh', lastname='Yetayeh',age=250, country='Finland', city='Helsinki', gender='male'):
        self.gender = gender
        super().__init__(firstname, lastname,age, country, city)
    def person_info(self):
        gender = 'He' if self.gender =='male' else 'She'
        return f'{self.firstname} {self.lastname} is {self.age} years old. {gender} lives in {self.city}, {self.country}.'

s1 = Student('Eyob', 'Yetayeh', 30, 'Finland', 'Helsinki','male')
s2 = Student('Lidiya', 'Teklemariam', 28, 'Finland', 'Espoo', 'female')
print(s1.person_info())
s1.add_skill('JavaScript')
s1.add_skill('React')
s1.add_skill('Python')
print(s1.skills)

print(s2.person_info())
s2.add_skill('Organizing')
s2.add_skill('Marketing')
s2.add_skill('Digital Marketing')
print(s2.skills)
```

```sh
Eyob Yetayeh is 30 years old. He lives in Helsinki, Finland.
['JavaScript', 'React', 'Python']
Lidiya Teklemariam is 28 years old. She lives in Espoo, Finland.
['Organizing', 'Marketing', 'Digital Marketing']
```

<div dir="rtl">

ما می‌توانیم از تابع داخلی super() یا نام والد یعنی Person برای به ارث بردن خودکار متدها و خصوصیات از والدش استفاده کنیم. در مثال بالا ما متد والد را بازنویسی کردیم. متد فرزند یک ویژگی متفاوت دارد، می‌تواند تشخیص دهد که جنسیت مذکر است یا مؤنث و ضمیر مناسب (He/She) را تخصیص دهد.

🌕 اکنون، شما با یک قدرت فوق‌العاده برنامه‌نویسی کاملاً شارژ شده‌اید. حالا برای مغز و عضلات خود چند تمرین انجام دهید.

</div>

---

<div dir="rtl" align="right">

**💡 نکته**

**آشنایی سریع با `dataclass` (پایتون ۳.۷+):**
اگر کلاسی فقط برای نگهداری داده می‌سازید، با `@dataclass` دیگر نیازی به نوشتن دستی `__init__` و `__repr__` ندارید:

</div>

```python
from dataclasses import dataclass

@dataclass
class Student:
  name: str
  city: str
  score: float = 0.0

s = Student("سارا", "اصفهان", 19.5)
print(s)  # Student(name='سارا', city='اصفهان', score=19.5)
```

---

---

<div dir="rtl" align="right">

**🆕 جدید در پایتون ۳.۱۴ — ارجاع به خودِ کلاس بدون کوتیشن (PEP 649 / 749):**

در پایتون ۳.۱۳ و قبل‌تر، نوشتن نام یک کلاس داخل بدنه خودش در Type Hint خطای `NameError` می‌داد مگر آن را داخل کوتیشن می‌گذاشتید. در **پایتون ۳.۱۴** این کد مستقیماً اجرا می‌شود:

</div>

```python
class Node:
    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next

head = Node(10, Node(20))
print(head.value, head.next.value)  # 10 20
```

---

<div dir="rtl">

## 💻 تمرین‌ها: روز ۲۱

### تمرین‌ها: سطح ۱

1. پایتون ماژولی به نام _statistics_ دارد و ما می‌توانیم از این ماژول برای انجام تمام محاسبات آماری استفاده کنیم. با این حال، برای یادگیری نحوه ساختن تابع و استفاده مجدد از آن، بیایید سعی کنیم برنامه‌ای توسعه دهیم که معیارهای گرایش به مرکز یک نمونه (میانگین، میانه، مد) و معیارهای پراکندگی (دامنه، واریانس، انحراف معیار) را محاسبه کند. علاوه بر این معیارها، حداقل، حداکثر، تعداد، صدک و توزیع فراوانی نمونه را پیدا کنید. شما می‌توانید کلاسی به نام Statistics ایجاد کنید و تمام توابعی که محاسبات آماری را انجام می‌دهند به عنوان متدهای کلاس Statistics ایجاد کنید. خروجی زیر را بررسی کنید.

</div>

```py
ages =

print('Count:', data.count()) # 25
print('Sum: ', data.sum()) # 744
print('Min: ', data.min()) # 24
print('Max: ', data.max()) # 38
print('Range: ', data.range()) # 14
print('Mean: ', data.mean()) # 30
print('Median: ', data.median()) # 29
print('Mode: ', data.mode()) # {'mode': 26, 'count': 5}
print('Standard Deviation: ', data.std()) # 4.2
print('Variance: ', data.var()) # 17.5
print('Frequency Distribution: ', data.freq_dist()) # [(20.0, 26), (16.0, 27), (12.0, 32), (8.0, 37), (8.0, 34), (8.0, 33), (8.0, 31), (8.0, 24), (4.0, 38), (4.0, 29), (4.0, 25)]
```

```sh
# you output should look like this
print(data.describe())
Count: 25
Sum:  744
Min:  24
Max:  38
Range:  14
Mean:  30
Median:  29
Mode:  (26, 5)
Variance:  17.5
Standard Deviation:  4.2
Frequency Distribution: [(20.0, 26), (16.0, 27), (12.0, 32), (8.0, 37), (8.0, 34), (8.0, 33), (8.0, 31), (8.0, 24), (4.0, 38), (4.0, 29), (4.0, 25)]
```

<div dir="rtl">

### تمرین‌ها: سطح ۲

۱. یک کلاس به نام `PersonAccount` بسازید. این کلاس دارای ویژگی‌های `firstname` (نام)، `lastname` (نام خانوادگی)، `incomes` (درآمدها) و `expenses` (هزینه‌ها) است. همچنین دارای متدهای `total_income` (مجموع درآمد)، `total_expense` (مجموع هزینه)، `account_info` (اطلاعات حساب)، `add_income` (افزودن درآمد)، `add_expense` (افزودن هزینه) و `account_balance` (موجودی حساب) می‌باشد. درآمدها مجموعه‌ای از مبالغ درآمد به همراه توضیحات آن‌هاست. همین امر در مورد هزینه‌ها نیز صادق است.

🎉 تبریک! 🎉

</div>

---

<div align="center" dir="rtl">

[→ روز 20: مدیریت بسته‌ها با pip](./20_python_package_manager.md) · [🏠 فهرست دوره](../README.md) · [روز 22: وب اسکرپینگ (Web Scraping) ←](./22_web_scraping.md)

<br>

<sub>منبع اصلی: <a href="https://github.com/Asabeneh/30-Days-Of-Python">Asabeneh/30-Days-Of-Python</a> · بازنویسی، بهبود و زیباسازی فارسی برای یادگیری بهتر کاربران فارسی‌زبان</sub>

</div>
