<div align="center">
  <img src="../assets/lesson_banner.png" alt="۳۰ روز یادگیری پایتون" width="100%" />
  <h1>روز 08: دیکشنری‌ها (Dictionaries)</h1>
  <p><sub>نسخه فارسی بهبودیافته بر پایه <a href="https://github.com/Asabeneh/30-Days-Of-Python">30-Days-Of-Python</a> اثر Asabeneh Yetayeh · به‌روزرسانی‌شده برای Python 3.15.3</sub></p>
</div>

<div align="center" dir="rtl">

[→ روز 07: مجموعه‌ها (Sets)](./07_sets.md) · [🏠 فهرست دوره](../README.md) · [روز 09: دستورات شرطی ←](./09_conditionals.md)

</div>

---

<div dir="rtl">

## فهرست مطالب این درس

- [دیکشنری‌ها](#دیکشنریها)
  - [ایجاد یک دیکشنری](#ایجاد-یک-دیکشنری)
  - [طول دیکشنری](#طول-دیکشنری)
  - [دسترسی به آیتم‌های دیکشنری](#دسترسی-به-آیتمهای-دیکشنری)
  - [افزودن آیتم به دیکشنری](#افزودن-آیتم-به-دیکشنری)
  - [ویرایش آیتم‌ها در دیکشنری](#ویرایش-آیتمها-در-دیکشنری)
  - [بررسی وجود کلید در دیکشنری](#بررسی-وجود-کلید-در-دیکشنری)
  - [حذف زوج‌های کلید و مقدار از دیکشنری](#حذف-زوجهای-کلید-و-مقدار-از-دیکشنری)
  - [تبدیل دیکشنری به فهرستی از آیتم‌ها](#تبدیل-دیکشنری-به-فهرستی-از-آیتمها)
  - [پاک‌سازی دیکشنری](#پاکسازی-دیکشنری)
  - [حذف یک دیکشنری](#حذف-یک-دیکشنری)
  - [کپی گرفتن از دیکشنری](#کپی-گرفتن-از-دیکشنری)
  - [دریافت کلیدهای دیکشنری به صورت فهرست](#دریافت-کلیدهای-دیکشنری-به-صورت-فهرست)
  - [دریافت مقادیر دیکشنری به صورت فهرست](#دریافت-مقادیر-دیکشنری-به-صورت-فهرست)
- [💻 تمرین‌ها: روز ۸](#تمرینها-روز-۸)

</div>

---

<div dir="rtl">

## دیکشنری‌ها

دیکشنری یک نوع دادهٔ مجموعه‌ایِ زوجی (کلید: مقدار) و قابل تغییر (mutable) است که از **پایتون ۳.۷ به بعد ترتیب درج (insertion order) را حفظ می‌کند**.

![مقایسه ۴ ساختار داده اصلی پایتون](../assets/data_structures.png)

### ایجاد یک دیکشنری

برای ایجاد دیکشنری از آکولادها {} یا تابع داخلی *dict()* استفاده می‌کنیم.

</div>

```py
# سینتکس
empty_dict = {}
# دیکشنری با مقادیر داده
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
```

<div dir="rtl">

**مثال:**

</div>

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }
```

<div dir="rtl">

دیکشنری بالا نشان می‌دهد که مقدار می‌تواند هر نوع داده‌ای باشد: string، boolean، list، tuple، set یا یک دیکشنری.

### طول دیکشنری

تعداد زوج‌های 'کلید: مقدار' را در دیکشنری بررسی می‌کند.

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(len(dct)) # 4
```

<div dir="rtl">

**مثال:**

</div>

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_married':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }
print(len(person)) # 7

```

<div dir="rtl">

### دسترسی به آیتم‌های دیکشنری

می‌توانیم با ارجاع به نام کلید، به آیتم‌های دیکشنری دسترسی پیدا کنیم.

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct['key1']) # value1
print(dct['key4']) # value4
```

<div dir="rtl">

**مثال:**

</div>

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }
print(person['first_name']) # Asabeneh
print(person['country'])    # Finland
print(person['skills'])     # ['JavaScript', 'React', 'Node', 'MongoDB', 'Python']
print(person['skills'][0])  # JavaScript
print(person['address']['street']) # Space street
print(person['city'])       # Error
```

<div dir="rtl">

دسترسی به یک آیتم با نام کلید اگر کلید وجود نداشته باشد خطا ایجاد می‌کند. برای اجتناب از این خطا ابتدا باید بررسی کنیم که آیا کلید وجود دارد یا می‌توانیم از متد *get* استفاده کنیم. متد get اگر کلید وجود نداشته باشد مقدار None (نوع دادهٔ NoneType) را برمی‌گرداند.

</div>

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }
print(person.get('first_name')) # Asabeneh
print(person.get('country'))    # Finland
print(person.get('skills')) #['JavaScript', 'React', 'Node', 'MongoDB', 'Python']
print(person.get('city'))   # None
```

<div dir="rtl">

### افزودن آیتم به دیکشنری

می‌توانیم زوج‌های کلید و مقدار جدید به دیکشنری اضافه کنیم

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct['key5'] = 'value5'
```

<div dir="rtl">

**مثال:**

</div>

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
        }
}
person['job_title'] = 'Instructor'
person['skills'].append('HTML')
print(person)
```

<div dir="rtl">

### ویرایش آیتم‌ها در دیکشنری

می‌توانیم آیتم‌ها را در یک دیکشنری ویرایش کنیم

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct['key1'] = 'value-one'
```

<div dir="rtl">

**مثال:**

</div>

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }
person['first_name'] = 'Eyob'
person['age'] = 252
```

<div dir="rtl">

### بررسی وجود کلید در دیکشنری

برای بررسی وجود یک کلید در دیکشنری از عملگر *in* استفاده می‌کنیم

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print('key2' in dct) # True
print('key5' in dct) # False
```

<div dir="rtl">

### حذف زوج‌های کلید و مقدار از دیکشنری

* *pop(key)*: آیتم با نام کلید مشخص‌شده را حذف می‌کند:
* *popitem()*: آخرین آیتم را حذف می‌کند
* *del*: آیتم با نام کلید مشخص‌شده را حذف می‌کند

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct.pop('key1') # removes key1 item
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct.popitem() # removes the last item
del dct['key2'] # removes key2 item
```

<div dir="rtl">

**مثال:**

</div>

```py
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
    }
person.pop('first_name')        # Removes the firstname item
person.popitem()                # Removes the address item
del person['is_married']        # Removes the is_married item
```

<div dir="rtl">

### تبدیل دیکشنری به فهرستی از آیتم‌ها

متد *items()* دیکشنری را به فهرستی از تاپل‌ها تبدیل می‌کند.

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct.items()) # dict_items([('key1', 'value1'), ('key2', 'value2'), ('key3', 'value3'), ('key4', 'value4')])
```

<div dir="rtl">

### پاک‌سازی دیکشنری

اگر آیتم‌های یک دیکشنری را نمی‌خواهیم، می‌توانیم با متد *clear()* آن‌ها را پاک کنیم

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
print(dct.clear()) # None
```

<div dir="rtl">

### حذف یک دیکشنری

اگر از دیکشنری استفاده نمی‌کنیم می‌توانیم آن را به طور کامل حذف کنیم

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
del dct
```

<div dir="rtl">

### کپی گرفتن از دیکشنری

می‌توانیم با متد *copy()* از دیکشنری کپی بگیریم. با استفاده از copy می‌توانیم از تغییر (mutation) دیکشنری اصلی جلوگیری کنیم.

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
dct_copy = dct.copy() # {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
```

<div dir="rtl">

### دریافت کلیدهای دیکشنری به صورت فهرست

متد *keys()* همهٔ کلیدهای یک دیکشنری را به صورت یک فهرست به ما می‌دهد.

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
keys = dct.keys()
print(keys)     # dict_keys(['key1', 'key2', 'key3', 'key4'])
```

<div dir="rtl">

### دریافت مقادیر دیکشنری به صورت فهرست

متد *values* همهٔ مقادیر یک دیکشنری را به صورت یک فهرست به ما می‌دهد.

</div>

```py
# سینتکس
dct = {'key1':'value1', 'key2':'value2', 'key3':'value3', 'key4':'value4'}
values = dct.values()
print(values)     # dict_values(['value1', 'value2', 'value3', 'value4'])
```

<div dir="rtl">

🌕 تو شگفت‌انگیزی. حالا با قدرت دیکشنری‌ها شارژ فوق‌العاده‌ای گرفته‌ای. همین حالا چالش‌های روز ۸ را کامل کردی و ۸ قدم به سوی عظمت جلوتر رفتی. حالا کمی تمرین برای مغز و عضلاتت انجام بده.

</div>

---

<div dir="rtl" align="right">

**💡 نکته**

**روش ایمن خواندن کلید و ادغام دیکشنری در پایتون ۳.۹+:**
به جای `d['missing']` که خطای `KeyError` می‌دهد، از `d.get('missing', مقدار_پیش‌فرض)` استفاده کنید. همچنین از پایتون ۳.۹ به بعد می‌توانید دو دیکشنری را با عملگر `|` ادغام کنید:

</div>

```python
defaults = {"lang": "fa", "theme": "dark"}
user_prefs = {"theme": "light"}
config = defaults | user_prefs  # {'lang': 'fa', 'theme': 'light'}
```

---

---

<div dir="rtl" align="right">

**🆕 جدید در پایتون ۳.۱۵ — نوع داخلی `frozendict` (PEP 814):**

پایتون ۳.۱۵ بالاخره شریک تغییرناپذیرِ دیکشنری را (مشابه `frozenset` برای مجموعه‌ها) به‌صورت داخلی اضافه کرد! `frozendict` ترتیب درج را حفظ می‌کند، در برابر تغییر خطای `TypeError` می‌دهد، تا زمانی که کلیدها و مقدارها قابل هش باشند **خودش هم hashable است** (می‌تواند کلید دیکشنری یا عضو `set` باشد)، و هنگام مقایسه `==` به ترتیب کلیدها حساس نیست. نکته مهم: `frozendict` زیرکلاس `dict` **نیست**؛ برای بررسی عمومی از `isinstance(x, collections.abc.Mapping)` استفاده کنید.

</div>

```python
from collections.abc import Mapping

config = frozendict({"lang": "fa", "theme": "dark"})
print(config["lang"])                   # fa
print(isinstance(config, dict))         # False
print(isinstance(config, Mapping))      # True

cache = {config: "loaded"}              # قابل استفاده به‌عنوان کلید دیکشنری!
# config["theme"] = "light"             # TypeError!
```

---

<div dir="rtl">

## 💻 تمرین‌ها: روز ۸

1. یک دیکشنری خالی به نام dog ایجاد کن
2. name، color، breed، legs، age را به دیکشنری dog اضافه کن
3. یک دیکشنری student بساز و first\_name، last\_name، gender، age، marital status، skills، country، city و address را به عنوان کلیدهای آن اضافه کن
4. طول دیکشنری student را بگیر
5. مقدار skills را بگیر و نوع دادهٔ آن را بررسی کن؛ باید list باشد
6. مقادیر skills را با افزودن یک یا دو مهارت تغییر بده
7. کلیدهای دیکشنری را به صورت فهرست بگیر
8. مقادیر دیکشنری را به صورت فهرست بگیر
9. دیکشنری را با استفاده از متد *items()* به یک فهرست از تاپل‌ها تبدیل کن
10. یکی از آیتم‌های دیکشنری را حذف کن
11. یکی از دیکشنری‌ها را حذف کن

🎉 تبریک! 🎉

</div>

---

<div align="center" dir="rtl">

[→ روز 07: مجموعه‌ها (Sets)](./07_sets.md) · [🏠 فهرست دوره](../README.md) · [روز 09: دستورات شرطی ←](./09_conditionals.md)

<br>

<sub>منبع اصلی: <a href="https://github.com/Asabeneh/30-Days-Of-Python">Asabeneh/30-Days-Of-Python</a> · بازنویسی، بهبود و زیباسازی فارسی برای یادگیری بهتر کاربران فارسی‌زبان</sub>

</div>
