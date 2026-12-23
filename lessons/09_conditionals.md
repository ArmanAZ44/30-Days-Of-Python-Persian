<div align="center">
  <img src="../assets/lesson_banner.png" alt="۳۰ روز یادگیری پایتون" width="100%" />
  <h1>روز 09: دستورات شرطی</h1>
  <p><sub>نسخه فارسی بهبودیافته بر پایه <a href="https://github.com/Asabeneh/30-Days-Of-Python">30-Days-Of-Python</a> اثر Asabeneh Yetayeh · به‌روزرسانی‌شده برای Python 3.15.3</sub></p>
</div>

<div align="center" dir="rtl">

[→ روز 08: دیکشنری‌ها (Dictionaries)](./08_dictionaries.md) · [🏠 فهرست دوره](../README.md) · [روز 10: حلقه‌ها (Loops) ←](./10_loops.md)

</div>

---

<div dir="rtl">

## فهرست مطالب این درس

- [دستورات شرطی](#دستورات-شرطی)
  - [شرط If](#شرط-if)
  - [If Else](#if-else)
  - [If Elif Else](#if-elif-else)
  - [شکل کوتاه](#شکل-کوتاه)
  - [شرط‌های تودرتو](#شرطهای-تودرتو)
  - [شرط If و عملگرهای منطقی](#شرط-if-و-عملگرهای-منطقی)
  - [عملگرهای منطقی If و Or](#عملگرهای-منطقی-if-و-or)
- [💻 تمرین‌ها: روز ۹](#تمرینها-روز-۹)
  - [تمرین‌ها: سطح ۱](#تمرینها-سطح-۱)
  - [تمرین‌ها: سطح ۲](#تمرینها-سطح-۲)
  - [تمرین‌ها: سطح ۳](#تمرینها-سطح-۳)

</div>

---

<div dir="rtl">

## دستورات شرطی

به‌طور پیش‌فرض، دستورات در اسکریپت پایتون به ترتیب از بالا به پایین اجرا می‌شوند. اگر منطق پردازش ایجاب کند، جریان اجرای ترتیبی می‌تواند به دو روش تغییر کند:

- اجرای شرطی: یک بلوک از یک یا چند دستور در صورت درست (true) بودن یک عبارت خاص اجرا خواهد شد.
- اجرای تکراری: یک بلوک از یک یا چند دستور تا زمانی که یک عبارت خاص درست (true) باشد، به طور مکرر اجرا خواهد شد. در این بخش، ما دستورات _if_، _else_ و _elif_ را پوشش خواهیم داد. عملگرهای مقایسه‌ای و منطقی که در بخش‌های قبل یاد گرفتیم در اینجا مفید خواهند بود.

### شرط If

در پایتون و سایر زبان‌های برنامه‌نویسی، کلمه کلیدی _if_ برای بررسی درست بودن یک شرط و اجرای یک بلوک کد استفاده می‌شود. تورفتگی بعد از دو نقطه را به خاطر بسپارید.

</div>

```py
# سینتکس
if condition:
    # این بخش از کد برای شرایط درست اجرا می‌شود
```

<div dir="rtl">

**مثال: ۱**

</div>

```py
a = 3
if a > 0:
    print('A is a positive number')
# A is a positive number
```

<div dir="rtl">

همانطور که در مثال بالا می‌بینید، ۳ بزرگتر از ۰ است. شرط درست بود و بلوک کد اجرا شد. با این حال، اگر شرط نادرست باشد، نتیجه را نمی‌بینیم. برای دیدن نتیجه شرط نادرست، باید بلوک دیگری داشته باشیم که _else_ خواهد بود.

### If Else

اگر شرط درست باشد، بلوک اول اجرا می‌شود، در غیر این صورت شرط else اجرا خواهد شد.

</div>

```py
# سینتکس
if condition:
    # این بخش از کد برای شرایط درست اجرا می‌شود
else:
     # این بخش از کد برای شرایط نادرست اجرا می‌شود
```

<div dir="rtl">

**مثال:**

</div>

```py
a = 3
if a < 0:
    print('A is a negative number')
else:
    print('A is a positive number')
```

<div dir="rtl">

شرط بالا نادرست است، بنابراین بلوک else اجرا شد. اگر شرایط ما بیش از دو حالت باشد چه؟ می‌توانیم از _elif_ استفاده کنیم.

### If Elif Else

در زندگی روزمره، ما به صورت روزانه تصمیم‌گیری می‌کنیم. ما با بررسی یک یا دو شرط تصمیم نمی‌گیریم بلکه با چندین شرط. همانند زندگی، برنامه‌نویسی نیز پر از شرط است. ما از _elif_ زمانی استفاده می‌کنیم که چندین شرط داشته باشیم.

</div>

```py
# سینتکس
if condition:
    # کد
elif condition:
    # کد
else:
    # کد

```

<div dir="rtl">

**مثال:**

</div>

```py
a = 0
if a > 0:
    print('A is a positive number')
elif a < 0:
    print('A is a negative number')
else:
    print('A is zero')
```

<div dir="rtl">

### شکل کوتاه

</div>

```py
# سینتکس
code if condition else code
```

<div dir="rtl">

**مثال:**

</div>

```py
a = 3
print('A is positive') if a > 0 else print('A is negative') # شرط اول برقرار شد، 'A is positive' چاپ می‌شود
```

<div dir="rtl">

### شرط‌های تودرتو

شرط‌ها می‌توانند تودرتو باشند.

</div>

```py
# سینتکس
if condition:
    # کد
    if condition:
    # کد
```

<div dir="rtl">

**مثال:**

</div>

```py
a = 0
if a > 0:
    if a % 2 == 0:
        print('A is a positive and even integer')
    else:
        print('A is a positive number')
elif a == 0:
    print('A is zero')
else:
    print('A is a negative number')

```

<div dir="rtl">

می‌توانیم با استفاده از عملگر منطقی _and_ از نوشتن شرط‌های تودرتو جلوگیری کنیم.

### شرط If و عملگرهای منطقی

</div>

```py
# سینتکس
if condition and condition:
    # کد
```

<div dir="rtl">

**مثال:**

</div>

```py
a = 0
if a > 0 and a % 2 == 0:
        print('A is an even and positive integer')
elif a > 0 and a % 2 !=  0:
     print('A is a positive integer')
elif a == 0:
    print('A is zero')
else:
    print('A is negative')
```

<div dir="rtl">

### عملگرهای منطقی If و Or

</div>

```py
# سینتکس
if condition or condition:
    # کد
```

<div dir="rtl">

**مثال:**

</div>

```py
user = 'James'
access_level = 3
if user == 'admin' or access_level >= 4:
        print('Access granted!')
else:
    print('Access denied!')
```

<div dir="rtl">

🌕 شما عالی عمل می‌کنید. هرگز تسلیم نشوید زیرا چیزهای بزرگ زمان می‌برند. شما به تازگی چالش‌های روز ۹ را به پایان رسانده‌اید و ۹ قدم در راه رسیدن به بزرگی خود جلوتر هستید. اکنون چند تمرین برای مغز و عضلات خود انجام دهید.

</div>

---

<div dir="rtl" align="right">

**💡 نکته**

**ساختار جدید `match-case` در پایتون ۳.۱۰+:**
وقتی چند حالت مختلف را با هم مقایسه می‌کنید، به جای زنجیره طولانی `if / elif / elif` می‌توانید از `match-case` استفاده کنید:

</div>

```python
status_code = 404

match status_code:
  case 200:
      print("درخواست موفق بود")
  case 401 | 403:
      print("خطای دسترسی یا احراز هویت")
  case 404:
      print("صفحه پیدا نشد")
  case _:
      print(f"وضعیت نامشخص: {status_code}")
```

---

<div dir="rtl">

## 💻 تمرین‌ها: روز ۹

### تمرین‌ها: سطح ۱

۱. ورودی کاربر را با استفاده از `input(“Enter your age: ”)‍` دریافت کنید. اگر کاربر ۱۸ سال یا بیشتر سن داشت، به او بازخورد دهید: شما برای رانندگی به اندازه کافی بزرگ شده‌اید. اگر زیر ۱۸ سال بود، به او بازخورد دهید تا تعداد سال‌های باقیمانده را منتظر بماند. خروجی:

</div>

    ```sh
    Enter your age: 30
    You are old enough to learn to drive.
    Output:
    Enter your age: 15
    You need 3 more years to learn to drive.
    ```

<div dir="rtl">

۲. مقادیر `my_age` و `your_age` را با استفاده از `if...else` مقایسه کنید. چه کسی بزرگتر است (من یا شما)؟ از `input(“Enter your age: ”)‍` برای دریافت سن به عنوان ورودی استفاده کنید. می‌توانید از یک شرط تودرتو برای چاپ "سال" برای اختلاف سنی ۱ سال، "سال‌ها" برای اختلاف‌های بزرگتر، و یک متن سفارشی اگر `my_age = your_age` استفاده کنید. خروجی:

</div>

    ```sh
    Enter your age: 30
    You are 5 years older than me.
    ```

<div dir="rtl">

۳. دو عدد از کاربر با استفاده از `input` دریافت کنید. اگر a بزرگتر از b بود، `a is greater than b` را برگردانید، اگر a کوچکتر از b بود، `a is smaller than b` را برگردانید، در غیر این صورت `a is equal to b` را برگردانید. خروجی:

</div>

```sh
Enter number one: 4
Enter number two: 3
4 is greater than 3
```

<div dir="rtl">

### تمرین‌ها: سطح ۲

   ۱. کدی بنویسید که به دانش‌آموزان بر اساس نمراتشان نمره بدهد:

</div>

        ```sh
        90-100, A
        80-89, B
        70-79, C
        60-69, D
        0-59, F
        ```

<div dir="rtl">

۲. ماه را از ورودی کاربر دریافت کنید، سپس بررسی کنید که فصل پاییز، زمستان، بهار یا تابستان است. اگر ورودی کاربر:
    سپتامبر، اکتبر یا نوامبر باشد، فصل پاییز است.
    دسامبر، ژانویه یا فوریه باشد، فصل زمستان است.
    مارس، آوریل یا مه باشد، فصل بهار است.
    ژوئن، ژوئیه یا اوت باشد، فصل تابستان است.
   
   ۳. لیست زیر شامل چند میوه است:

</div>

    ```sh
    fruits = ['banana', 'orange', 'mango', 'lemon']
    ```

<div dir="rtl">

اگر میوه‌ای در لیست وجود نداشت، آن را به لیست اضافه کرده و لیست اصلاح شده را چاپ کنید. اگر میوه وجود داشت، چاپ کنید ('That fruit already exist in the list').

### تمرین‌ها: سطح ۳

   ۱. در اینجا یک دیکشنری شخص داریم. با خیال راحت آن را تغییر دهید!

</div>

```py
        person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
```

<div dir="rtl">

* بررسی کنید که آیا دیکشنری شخص کلید `skills` را دارد، اگر چنین است مهارت میانی را در لیست `skills` چاپ کنید.
     * بررسی کنید که آیا دیکشنری شخص کلید `skills` را دارد، اگر چنین است بررسی کنید که آیا شخص مهارت 'Python' را دارد و نتیجه را چاپ کنید.
     * اگر مهارت‌های یک شخص فقط شامل `JavaScript` و `React` باشد، چاپ کنید ('He is a front end developer')، اگر مهارت‌های شخص شامل `Node`، `Python`، `MongoDB` باشد، چاپ کنید ('He is a backend developer')، اگر مهارت‌های شخص شامل `React`، `Node` و `MongoDB` باشد، چاپ کنید ('He is a fullstack developer')، در غیر این صورت چاپ کنید ('unknown title') - برای نتایج دقیق‌تر می‌توان شرایط بیشتری را تودرتو کرد!
     * اگر شخص متاهل است و در فنلاند زندگی می‌کند، اطلاعات را در قالب زیر چاپ کنید:

</div>

```py
    Asabeneh Yetayeh lives in Finland. He is married.
```

<div dir="rtl">

🎉 تبریک! 🎉

</div>

---

<div align="center" dir="rtl">

[→ روز 08: دیکشنری‌ها (Dictionaries)](./08_dictionaries.md) · [🏠 فهرست دوره](../README.md) · [روز 10: حلقه‌ها (Loops) ←](./10_loops.md)

<br>

<sub>منبع اصلی: <a href="https://github.com/Asabeneh/30-Days-Of-Python">Asabeneh/30-Days-Of-Python</a> · بازنویسی، بهبود و زیباسازی فارسی برای یادگیری بهتر کاربران فارسی‌زبان</sub>

</div>
