<div align="center">
  <img src="../assets/lesson_banner.png" alt="۳۰ روز یادگیری پایتون" width="100%" />
  <h1>روز 15: خطاها و عیب‌یابی در پایتون</h1>
  <p><sub>نسخه فارسی بهبودیافته بر پایه <a href="https://github.com/Asabeneh/30-Days-Of-Python">30-Days-Of-Python</a> اثر Asabeneh Yetayeh · به‌روزرسانی‌شده برای Python 3.15.3</sub></p>
</div>

<div align="center" dir="rtl">

[→ روز 14: توابع مرتبه بالا و دکوراتورها](./14_higher_order_functions.md) · [🏠 فهرست دوره](../README.md) · [روز 16: تاریخ و زمان در پایتون ←](./16_python_datetime.md)

</div>

---

<div dir="rtl">

## فهرست مطالب این درس

- [انواع خطاهای پایتون](#انواع-خطاهای-پایتون)
  - [SyntaxError](#syntaxerror)
  - [NameError](#nameerror)
  - [IndexError](#indexerror)
  - [ModuleNotFoundError](#modulenotfounderror)
  - [AttributeError](#attributeerror)
  - [KeyError](#keyerror)
  - [TypeError](#typeerror)
  - [ImportError](#importerror)
  - [ValueError](#valueerror)
  - [ZeroDivisionError](#zerodivisionerror)
- [💻 تمرین‌ها: روز ۱۵](#تمرینها-روز-۱۵)

</div>

---

<div dir="rtl">

## انواع خطاهای پایتون

وقتی کد می‌نویسیم، رایج است که یک غلط املایی یا خطای رایج دیگری داشته باشیم. اگر کد ما اجرا نشود، مفسر پایتون پیامی را نمایش می‌دهد که حاوی بازخوردی با اطلاعاتی در مورد محل وقوع مشکل و نوع خطا است. همچنین گاهی اوقات پیشنهادهایی برای رفع احتمالی آن به ما ارائه می‌دهد. درک انواع مختلف خطاها در زبان‌های برنامه‌نویسی به ما کمک می‌کند تا کد خود را به سرعت اشکال‌زدایی (debug) کنیم و همچنین ما را در کاری که انجام می‌دهیم بهتر می‌کند.

بیایید رایج‌ترین انواع خطا را یک به یک ببینیم. ابتدا بیایید شل تعاملی پایتون (Python interactive shell) خود را باز کنیم. به ترمینال کامپیوتر خود بروید و 'python' را بنویسید. شل تعاملی پایتون باز خواهد شد.

![راهنمای سریع ۸ خطای رایج در پایتون](../assets/python_errors_map.png)

### SyntaxError

**مثال ۱: SyntaxError**

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> print 'hello world'
  File "<stdin>", line 1
    print 'hello world'
                      ^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print('hello world')?
>>>
```

<div dir="rtl">

همانطور که می‌بینید، ما یک خطای نحوی (syntax error) داشتیم زیرا فراموش کردیم رشته را داخل پرانتز قرار دهیم و پایتون از قبل راه‌حل را پیشنهاد می‌دهد. بیایید آن را اصلاح کنیم.

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> print 'hello world'
  File "<stdin>", line 1
    print 'hello world'
                      ^
SyntaxError: Missing parentheses in call to 'print'. Did you mean print('hello world')?
>>> print('hello world')
hello world
>>>
```

<div dir="rtl">

خطا از نوع _SyntaxError_ بود. پس از اصلاح، کد ما بدون هیچ مشکلی اجرا شد. بیایید انواع خطای بیشتری را ببینیم.

### NameError

**مثال ۱: NameError**

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> print(age)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'age' is not defined
>>>
```

<div dir="rtl">

همانطور که از پیام بالا می‌بینید، نام age تعریف نشده است. بله، درست است که ما متغیر age را تعریف نکرده بودیم اما سعی داشتیم آن را طوری چاپ کنیم که گویی آن را تعریف کرده‌ایم. حالا، بیایید با تعریف و تخصیص یک مقدار به آن، این مشکل را برطرف کنیم.

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> print(age)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'age' is not defined
>>> age = 25
>>> print(age)
25
>>>
```

<div dir="rtl">

نوع خطا _NameError_ بود. ما با تعریف نام متغیر، خطا را اشکال‌زدایی کردیم.

### IndexError

**مثال ۱: IndexError**

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> numbers = [1, 2, 3, 4, 5]
>>> numbers[5]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: list index out of range
>>>
```

<div dir="rtl">

در مثال بالا، پایتون یک _IndexError_ ایجاد کرد، زیرا لیست فقط اندیس‌هایی از ۰ تا ۴ دارد، بنابراین این اندیس خارج از محدوده بود.

### ModuleNotFoundError

**مثال ۱: ModuleNotFoundError**

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'maths'
>>>
```

<div dir="rtl">

در مثال بالا، من عمداً یک s اضافی به math اضافه کردم و خطای _ModuleNotFoundError_ ایجاد شد. بیایید با حذف s اضافی از math آن را اصلاح کنیم.

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'maths'
>>> import math
>>>
```

<div dir="rtl">

ما آن را اصلاح کردیم، پس بیایید از برخی از توابع ماژول math استفاده کنیم.

### AttributeError

**مثال ۱: AttributeError**

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'maths'
>>> import math
>>> math.PI
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: module 'math' has no attribute 'PI'
>>>
```

<div dir="rtl">

همانطور که می‌بینید، دوباره اشتباه کردم! به جای `pi`، سعی کردم ثابت `PI` را از ماژول `math` فراخوانی کنم. این کار باعث بروز خطای `AttributeError` شد، به این معنی که این ویژگی در ماژول وجود ندارد. بیایید آن را با تغییر `PI` به `pi` اصلاح کنیم.

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'maths'
>>> import math
>>> math.PI
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: module 'math' has no attribute 'PI'
>>> math.pi
3.141592653589793
>>>
```

<div dir="rtl">

حالا، وقتی pi را از ماژول math فراخوانی می‌کنیم، نتیجه را دریافت کردیم.

### KeyError

**مثال ۱: KeyError**

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> users = {'name':'Asab', 'age':250, 'country':'Finland'}
>>> users['name']
'Asab'
>>> users['county']
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'county'
>>>
```

<div dir="rtl">

همانطور که می‌بینید، در کلیدی که برای گرفتن مقدار دیکشنری استفاده شد، یک غلط املایی وجود داشت. بنابراین، این یک key error است و رفع آن کاملاً ساده است. بیایید این کار را انجام دهیم!

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> user = {'name':'Asab', 'age':250, 'country':'Finland'}
>>> user['name']
'Asab'
>>> user['county']
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'county'
>>> user['country']
'Finland'
>>>
```

<div dir="rtl">

ما خطا را اشکال‌زدایی کردیم، کد ما اجرا شد و ما مقدار را دریافت کردیم.

### TypeError

**مثال ۱: TypeError**

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> 4 + '3'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>>
```

<div dir="rtl">

در مثال بالا، یک TypeError ایجاد می‌شود زیرا ما نمی‌توانیم یک عدد را به یک رشته اضافه کنیم. راه‌حل اول این است که رشته را به int یا float تبدیل کنیم. راه‌حل دیگر این است که عدد را به یک رشته تبدیل کنیم (در این صورت نتیجه '43' خواهد بود). بیایید راه‌حل اول را دنبال کنیم.

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> 4 + '3'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unsupported operand type(s) for +: 'int' and 'str'
>>> 4 + int('3')
7
>>> 4 + float('3')
7.0
>>>
```

<div dir="rtl">

خطا برطرف شد و ما نتیجه‌ای را که انتظار داشتیم، دریافت کردیم.

### ImportError

**مثال ۱: TypeError**

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from math import power
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ImportError: cannot import name 'power' from 'math'
>>>
```

<div dir="rtl">

تابعی به نام power در ماژول math وجود ندارد، نام آن چیز دیگری است: _pow_. بیایید آن را اصلاح کنیم:

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from math import power
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ImportError: cannot import name 'power' from 'math'
>>> from math import pow
>>> pow(2,3)
8.0
>>>
```

<div dir="rtl">

### ValueError

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> int('12a')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: invalid literal for int() with base 10: '12a'
>>>
```

<div dir="rtl">

در این حالت ما نمی‌توانیم رشته داده شده را به عدد تبدیل کنیم، به دلیل وجود حرف 'a' در آن.

### ZeroDivisionError

</div>

```py
asabeneh@Asabeneh:~$ python
Python 3.9.6 (default, Jun 28 2021, 15:26:21)
[Clang 11.0.0 (clang-1100.0.33.8)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> 1/0
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ZeroDivisionError: division by zero
>>>
```

<div dir="rtl">

ما نمی‌توانیم یک عدد را بر صفر تقسیم کنیم.

ما برخی از انواع خطاهای پایتون را پوشش دادیم، اگر می‌خواهید در مورد آن بیشتر بدانید، مستندات پایتون در مورد انواع خطاهای پایتون را بررسی کنید.
اگر در خواندن انواع خطاها خوب باشید، قادر خواهید بود باگ‌های خود را به سرعت برطرف کنید و همچنین به برنامه‌نویس بهتری تبدیل خواهید شد.

🌕 شما در حال درخشیدن هستید. شما نیمی از راه خود را به سوی عظمت طی کرده‌اید. اکنون چند تمرین برای مغز و عضلات خود انجام دهید.

<table width="100%">
<tr>
<td dir="rtl" align="right">

**💡 نکته**

**چطور پیام خطا (Traceback) را درست بخوانیم؟**
همیشه خواندن خطا را از **آخرین خط** شروع کنید:
1. نوع خطا (مثل `TypeError` یا `KeyError`) را ببینید.
2. توضیح انگلیسی کنار آن را بخوانید.
3. سپس یک خط بالاتر، نام فایل و شماره خطی را که خطا رخ داده پیدا کنید.

از پایتون ۳.۱۱ به بعد، پیام‌های خطا بسیار دقیق‌تر شده‌اند و دقیقاً زیر کاراکتر یا عبارت اشتباه خط می‌کشند!

</td>
</tr>
</table>

</div>

---

<div dir="rtl" align="right">

**🆕 جدید در پایتون ۳.۱۴ — خطایابی هوشمندانه‌تر، خروجی رنگی و دیباگ از راه دور:**

- پیام‌های خطای پایتون ۳.۱۴ دقیق‌تر شده‌اند (مثلاً پیشنهاد اصلاح غلط املایی کلمات کلیدی مانند `whille` ← `while`، پیام اختصاصی برای `elif` بعد از `else` و تشخیص پیشوندهای ناسازگار رشته).
- ابزارهای خط فرمان استاندارد `unittest`، `argparse`، `json` و `calendar` اکنون از **خروجی رنگی** پشتیبانی می‌کنند.
- با رابط دیباگر خارجی ایمن (**PEP 768**)، ابزارها و `pdb` می‌توانند بدون توقف یا راه‌اندازی مجدد، به یک پردازه پایتونی در حال اجرا متصل شوند.

</div>

---

---

<div dir="rtl" align="right">

**🆕 جدید در پایتون ۳.۱۵ — پیام‌های خطای دقیق‌تر و پروفایلر Tachyon (PEP 799):**

- پیشنهادهای اصلاح در پیام‌های خطای پایتون ۳.۱۵ اکنون **ویژگی‌های تودرتو (nested attributes) و نام‌های اشتباه متدها** را هم پوشش می‌دهند.
- پکیج جدید **`profiling`** اضافه شده است: `profiling.tracing` (جایگزین سازمان‌یافته `cProfile`؛ ماژول قدیمی `profile` منسوخ شده و در ۳.۱۷ حذف می‌شود) و **`profiling.sampling` (معروف به Tachyon)** — یک پروفایلر آماری بسیار سبک که می‌تواند حتی بدون ری‌استارت کردن به پردازه‌های زنده متصل شود:

</div>

```bash
python3 -m profiling.sampling run app.py
python3 -m profiling.sampling attach <PID> --live
python3 -m profiling.sampling run app.py --mode cpu --flamegraph -o profile.html
```

---

<div dir="rtl">

## 💻 تمرین‌ها: روز ۱۵

۱. شل تعاملی پایتون خود را باز کنید و تمام مثال‌های پوشش داده شده در این بخش را امتحان کنید.

🎉 تبریک می‌گویم! 🎉

</div>

---

<div align="center" dir="rtl">

[→ روز 14: توابع مرتبه بالا و دکوراتورها](./14_higher_order_functions.md) · [🏠 فهرست دوره](../README.md) · [روز 16: تاریخ و زمان در پایتون ←](./16_python_datetime.md)

<br>

<sub>منبع اصلی: <a href="https://github.com/Asabeneh/30-Days-Of-Python">Asabeneh/30-Days-Of-Python</a> · بازنویسی، بهبود و زیباسازی فارسی برای یادگیری بهتر کاربران فارسی‌زبان</sub>

</div>
