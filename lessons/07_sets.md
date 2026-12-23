<div align="center">
  <img src="../assets/lesson_banner.png" alt="۳۰ روز یادگیری پایتون" width="100%" />
  <h1>روز 07: مجموعه‌ها (Sets)</h1>
  <p><sub>نسخه فارسی بهبودیافته بر پایه <a href="https://github.com/Asabeneh/30-Days-Of-Python">30-Days-Of-Python</a> اثر Asabeneh Yetayeh · به‌روزرسانی‌شده برای Python 3.15.3</sub></p>
</div>

<div align="center" dir="rtl">

[→ روز 06: تاپل‌ها (Tuples)](./06_tuples.md) · [🏠 فهرست دوره](../README.md) · [روز 08: دیکشنری‌ها (Dictionaries) ←](./08_dictionaries.md)

</div>

---

<div dir="rtl">

## فهرست مطالب این درس

- [مجموعه‌ها](#مجموعهها)
  - [ایجاد یک مجموعه](#ایجاد-یک-مجموعه)
  - [گرفتن طول مجموعه](#گرفتن-طول-مجموعه)
  - [دسترسی به آیتم‌ها در یک مجموعه](#دسترسی-به-آیتمها-در-یک-مجموعه)
  - [بررسی یک آیتم](#بررسی-یک-آیتم)
  - [افزودن آیتم به یک مجموعه](#افزودن-آیتم-به-یک-مجموعه)
  - [حذف آیتم‌ها از یک مجموعه](#حذف-آیتمها-از-یک-مجموعه)
  - [پاک کردن آیتم‌ها در یک مجموعه](#پاک-کردن-آیتمها-در-یک-مجموعه)
  - [حذف یک مجموعه](#حذف-یک-مجموعه)
  - [تبدیل لیست به مجموعه](#تبدیل-لیست-به-مجموعه)
  - [ادغام مجموعه‌ها](#ادغام-مجموعهها)
  - [پیدا کردن آیتم‌های اشتراک](#پیدا-کردن-آیتمهای-اشتراک)
  - [بررسی زیرمجموعه و ابرمجموعه](#بررسی-زیرمجموعه-و-ابرمجموعه)
  - [بررسی تفاضل بین دو مجموعه](#بررسی-تفاضل-بین-دو-مجموعه)
  - [یافتن تفاضل متقارن بین دو مجموعه](#یافتن-تفاضل-متقارن-بین-دو-مجموعه)
  - [مجموعه‌های مجزا](#مجموعههای-مجزا)
- [💻 تمرینات: روز ۷](#تمرینات-روز-۷)
  - [تمرینات: سطح ۱](#تمرینات-سطح-۱)
  - [تمرینات: سطح ۲](#تمرینات-سطح-۲)
  - [تمرینات: سطح ۳](#تمرینات-سطح-۳)

</div>

---

<div dir="rtl">

## مجموعه‌ها

مجموعه (Set) یک کالکشن از آیتم‌ها است. اجازه دهید شما را به درس ریاضیات دوران ابتدایی یا دبیرستان برگردانم. تعریف ریاضی مجموعه در پایتون نیز قابل استفاده است. مجموعه، کالکشنی از عناصر متمایز، نامرتب و بدون ایندکس است. در پایتون از مجموعه برای ذخیره آیتم‌های منحصر به فرد استفاده می‌شود و امکان یافتن *اجتماع* (*union*)، *اشتراک* (*intersection*)، *تفاضل* (*difference*)، *تفاضل متقارن* (*symmetric difference*)، *زیرمجموعه* (*subset*)، *ابرمجموعه* (*super set*) و *مجموعه مجزا* (*disjoint set*) در میان مجموعه‌ها وجود دارد.

![عملیات مجموعه‌ها در پایتون — نمودار ون](../assets/set_operations.png)

### ایجاد یک مجموعه

برای ایجاد یک مجموعه خالی، از تابع set() استفاده می‌کنیم. استفاده از آکولاد خالی {} یک دیکشنری ایجاد می‌کند.

  - ایجاد یک مجموعه خالی

<!-- end list -->

</div>

```py
# syntax
st = set()
```

<div dir="rtl">

- ایجاد یک مجموعه با آیتم‌های اولیه

<!-- end list -->

</div>

```py
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
```

<div dir="rtl">

**مثال:**

</div>

```py
# syntax
fruits = {'banana', 'orange', 'mango', 'lemon'}
```

<div dir="rtl">

### گرفتن طول مجموعه

ما از متد `**len()**` برای پیدا کردن طول یک مجموعه استفاده می‌کنیم.

</div>

```py
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
len(st)
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
len(fruits)
```

<div dir="rtl">

### دسترسی به آیتم‌ها در یک مجموعه

ما برای دسترسی به آیتم‌ها از حلقه‌ها استفاده می‌کنیم. این موضوع را در بخش حلقه‌ها خواهیم دید.

### بررسی یک آیتم

برای بررسی اینکه آیا یک آیتم در یک لیست وجود دارد یا نه، از عملگر عضویت `in` استفاده می‌کنیم.

</div>

```py
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
print("Does set st contain item3? ", 'item3' in st) # Does set st contain item3? True
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
print('mango' in fruits ) # True
```

<div dir="rtl">

### افزودن آیتم به یک مجموعه

هنگامی که یک مجموعه ایجاد شد، نمی‌توانیم هیچ آیتمی را تغییر دهیم اما می‌توانیم آیتم‌های اضافی به آن اضافه کنیم.

  - افزودن یک آیتم با استفاده از `add()`

<!-- end list -->

</div>

```py
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
st.add('item5')
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.add('lime')
```

<div dir="rtl">

- افزودن چندین آیتم با استفاده از `update()`
    متد `update()` اجازه می‌دهد چندین آیتم به یک مجموعه اضافه کنیم. `update()` یک آرگومان از نوع لیست می‌گیرد.

<!-- end list -->

</div>

```py
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
st.update(['item5','item6','item7'])
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = ('tomato', 'potato', 'cabbage','onion', 'carrot')
fruits.update(vegetables)
```

<div dir="rtl">

### حذف آیتم‌ها از یک مجموعه

ما می‌توانیم با استفاده از متد `remove()` یک آیتم را از مجموعه حذف کنیم. اگر آیتم پیدا نشود، متد `remove()` خطا ایجاد می‌کند، بنابراین بهتر است بررسی کنیم که آیا آیتم در مجموعه داده شده وجود دارد یا خیر. با این حال، متد `discard()` هیچ خطایی ایجاد نمی‌کند.

</div>

```py
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
st.remove('item2')
```

<div dir="rtl">

متد `pop()` یک آیتم تصادفی را از لیست حذف کرده و آیتم حذف شده را برمی‌گرداند.

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.pop()  # یک آیتم تصادفی را از مجموعه حذف می‌کند

```

<div dir="rtl">

اگر به آیتم حذف شده علاقه داریم.

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
removed_item = fruits.pop() 
```

<div dir="rtl">

### پاک کردن آیتم‌ها در یک مجموعه

اگر بخواهیم مجموعه را پاک یا خالی کنیم از متد `clear` استفاده می‌کنیم.

</div>

```py
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
st.clear()
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
fruits.clear()
print(fruits) # set()
```

<div dir="rtl">

### حذف یک مجموعه

اگر بخواهیم خود مجموعه را حذف کنیم از عملگر `del` استفاده می‌کنیم.

</div>

```py
# syntax
st = {'item1', 'item2', 'item3', 'item4'}
del st
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
del fruits
```

<div dir="rtl">

### تبدیل لیست به مجموعه

ما می‌توانیم لیست را به مجموعه و مجموعه را به لیست تبدیل کنیم. تبدیل لیست به مجموعه موارد تکراری را حذف می‌کند و فقط آیتم‌های منحصر به فرد حفظ می‌شوند.

</div>

```py
# syntax
lst = ['item1', 'item2', 'item3', 'item4', 'item1']
st = set(lst)  # {'item2', 'item4', 'item1', 'item3'} - ترتیب تصادفی است، زیرا مجموعه‌ها به طور کلی نامرتب هستند
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = ['banana', 'orange', 'mango', 'lemon','orange', 'banana']
fruits = set(fruits) # {'mango', 'lemon', 'banana', 'orange'}
```

<div dir="rtl">

### ادغام مجموعه‌ها

ما می‌توانیم دو مجموعه را با استفاده از متدهای _union()_ یا _update()_ یا نماد _|_ با هم ادغام کنیم.
z
  - Union (اجتماع)
    این متد یک مجموعه جدید را برمی‌گرداند.

<!-- end list -->

</div>

```py
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st3 = st1.union(st2) #st3 = st1 | st2
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
print(fruits.union(vegetables)) # {'lemon', 'carrot', 'tomato', 'banana', 'mango', 'orange', 'cabbage', 'potato', 'onion'}
# یا با استفاده از این
print(fruits | vegetables)
```

<div dir="rtl">

- Update
    این متد یک مجموعه را در مجموعه داده شده درج می‌کند.

<!-- end list -->

</div>

```py
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st1.update(st2) # محتویات st2 به st1 اضافه می‌شود
```

<div dir="rtl">

**مثال:**

</div>

```py
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
fruits.update(vegetables)
print(fruits) # {'lemon', 'carrot', 'tomato', 'banana', 'mango', 'orange', 'cabbage', 'potato', 'onion'}
```

<div dir="rtl">

### پیدا کردن آیتم‌های اشتراک

اشتراک (Intersection) یک مجموعه شامل آیتم‌هایی که در هر دو مجموعه وجود دارند را برمی‌گرداند یا می‌توان از نماد _&_ استفاده کرد. به مثال زیر توجه کنید

</div>

```py
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item3', 'item2'}
st1.intersection(st2) # {'item3', 'item2'}
# یا با استفاده از این: st1 & st2
```

<div dir="rtl">

**مثال:**

</div>

```py
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.intersection(even_numbers) # {0, 2, 4, 6, 8, 10}

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.intersection(dragon)     # {'o', 'n'}
# python & dragon
```

<div dir="rtl">

### بررسی زیرمجموعه و ابرمجموعه

یک مجموعه می‌تواند زیرمجموعه یا ابرمجموعه مجموعه‌های دیگر باشد:

  - زیرمجموعه: `issubset()`
  - ابرمجموعه: `issuperset`

<!-- end list -->

</div>

```py
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.issubset(st1) # True
st1.issuperset(st2) # True
```

<div dir="rtl">

**مثال:**

</div>

```py
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.issubset(even_numbers) # False, زیرا یک ابرمجموعه است
whole_numbers.issuperset(even_numbers) # True

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.issubset(dragon)     # False
```

<div dir="rtl">

### بررسی تفاضل بین دو مجموعه

این متد تفاضل بین دو مجموعه را برمی‌گرداند یا می‌توان از نماد _-_ برای این کار استفاده کرد.

</div>

```py
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.difference(st1) # set() : st2 - st1
st1.difference(st2) # {'item1', 'item4'} => st1\st2 : st2 - st1
```

<div dir="rtl">

**مثال:**

</div>

```py
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
whole_numbers.difference(even_numbers) # {1, 3, 5, 7, 9}

python = {'p', 'y', 't', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.difference(dragon)     # {'p', 'y', 't'}  - نتیجه نامرتب است (ویژگی مجموعه‌ها)
# python - dragon
dragon.difference(python)     # {'d', 'r', 'a', 'g'}
# dragon - python
```

<div dir="rtl">

### یافتن تفاضل متقارن بین دو مجموعه

این متد تفاضل متقارن بین دو مجموعه را برمی‌گرداند. این بدان معناست که مجموعه‌ای را برمی‌گرداند که شامل تمام آیتم‌های هر دو مجموعه است، به جز آیتم‌هایی که در هر دو مجموعه وجود دارند، به زبان ریاضی: (A\\B) ∪ (B\\A)

</div>

```py
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
# به معنی (A\B)∪(B\A) است
st2.symmetric_difference(st1) # {'item1', 'item4'} : st2 ^ st1
```

<div dir="rtl">

**مثال:**

</div>

```py
whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
some_numbers = {1, 2, 3, 4, 5}
whole_numbers.symmetric_difference(some_numbers) # {0, 6, 7, 8, 9, 10}

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.symmetric_difference(dragon)  # {'r', 't', 'p', 'y', 'g', 'a', 'd', 'h'}
# python ^ dragon
```

<div dir="rtl">

### مجموعه‌های مجزا

اگر دو مجموعه آیتم یا آیتم‌های مشترکی نداشته باشند، ما آنها را مجموعه‌های مجزا (disjoint sets) می‌نامیم. ما می‌توانیم با استفاده از متد `isdisjoint()` بررسی کنیم که آیا دو مجموعه مشترک هستند یا مجزا.

</div>

```py
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item2', 'item3'}
st2.isdisjoint(st1) # False
```

<div dir="rtl">

**مثال:**

</div>

```py
even_numbers = {0, 2, 4 ,6, 8}
odd_numbers = {1, 3, 5, 7, 9}
even_numbers.isdisjoint(odd_numbers) # True, چون هیچ آیتم مشترکی وجود ندارد

python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
python.isdisjoint(dragon)  # False, آیتم‌های مشترک وجود دارد {'o', 'n'}
```

<div dir="rtl">

🌕 شما یک ستاره در حال طلوع هستید. شما به تازگی چالش‌های روز ۷ را به پایان رسانده‌اید و ۷ قدم در مسیر خود به سوی عظمت جلوتر هستید. اکنون برای مغز و عضلات خود چند تمرین انجام دهید.

<table width="100%">
<tr>
<td dir="rtl" align="right">

**💡 نکته**

**اشتباه رایج مبتدیان با `{}`:**
دستور `s = {}` یک **دیکشنری خالی** می‌سازد، نه مجموعه! برای ساخت مجموعه خالی همیشه از `s = set()` استفاده کنید.

</td>
</tr>
</table>

## 💻 تمرینات: روز ۷

</div>

```py
# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]
```

<div dir="rtl">

### تمرینات: سطح ۱

۱. طول مجموعه it\_companies را پیدا کنید.
۲. 'Twitter' را به it\_companies اضافه کنید.
۳. چندین شرکت IT را به طور همزمان به مجموعه it\_companies اضافه کنید.
۴. یکی از شرکت‌ها را از مجموعه it\_companies حذف کنید.
۵. تفاوت بین `remove` و `discard` چیست؟

### تمرینات: سطح ۲

۱. A و B را ادغام کنید (Join).
۲. اشتراک A و B را پیدا کنید.
۳. آیا A زیرمجموعه B است؟
۴. آیا A و B مجموعه‌های مجزا هستند؟
۵. A را با B و B را با A ادغام کنید.
۶. تفاضل متقارن بین A و B چیست؟
۷. مجموعه‌ها را به طور کامل حذف کنید.

### تمرینات: سطح ۳

۱. لیست سنین (ages) را به یک مجموعه تبدیل کنید و طول لیست و مجموعه را مقایسه کنید، کدام یک بزرگتر است؟
۲. تفاوت بین انواع داده‌های زیر را توضیح دهید: رشته (string)، لیست (list)، تاپل (tuple) و مجموعه (set).
۳. *I am a teacher and I love to inspire and teach people.* در این جمله چند کلمه منحصر به فرد استفاده شده است؟ از متد `split` و مجموعه برای به دست آوردن کلمات منحصر به فرد استفاده کنید.

🎉 تبریک می‌گویم! 🎉

</div>

---

<div align="center" dir="rtl">

[→ روز 06: تاپل‌ها (Tuples)](./06_tuples.md) · [🏠 فهرست دوره](../README.md) · [روز 08: دیکشنری‌ها (Dictionaries) ←](./08_dictionaries.md)

<br>

<sub>منبع اصلی: <a href="https://github.com/Asabeneh/30-Days-Of-Python">Asabeneh/30-Days-Of-Python</a> · بازنویسی، بهبود و زیباسازی فارسی برای یادگیری بهتر کاربران فارسی‌زبان</sub>

</div>
