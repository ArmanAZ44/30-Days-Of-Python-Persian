<div align="center">
  <img src="../assets/lesson_banner.png" alt="۳۰ روز یادگیری پایتون" width="100%" />
  <h1>روز 23: محیط مجازی (Virtual Environment)</h1>
  <p><sub>نسخه فارسی بهبودیافته بر پایه <a href="https://github.com/Asabeneh/30-Days-Of-Python">30-Days-Of-Python</a> اثر Asabeneh Yetayeh · به‌روزرسانی‌شده برای Python 3.15.3</sub></p>
</div>

<div align="center" dir="rtl">

[→ روز 22: وب اسکرپینگ (Web Scraping)](./22_web_scraping.md) · [🏠 فهرست دوره](../README.md) · [روز 24: آمار و NumPy ←](./24_statistics.md)

</div>

---

<div dir="rtl">

## فهرست مطالب این درس

- [راه‌اندازی محیط‌های مجازی](#راهاندازی-محیطهای-مجازی)
- [💻 تمرین‌ها: روز ۲۳](#تمرینها-روز-۲۳)

</div>

---

<div dir="rtl">

## راه‌اندازی محیط‌های مجازی

برای شروع یک پروژه، بهتر است که یک محیط مجازی داشته باشید. محیط مجازی می‌تواند به ما در ایجاد یک محیط ایزوله یا جدا کمک کند. این کار به ما کمک می‌کند تا از تداخل وابستگی‌ها (dependencies) در پروژه‌های مختلف جلوگیری کنیم. اگر `pip freeze` را در ترمینال خود بنویسید، تمام پکیج‌های نصب شده روی کامپیوتر خود را خواهید دید. اگر از virtualenv استفاده کنیم، فقط به پکیج‌هایی دسترسی خواهیم داشت که مختص آن پروژه هستند. ترمینال خود را باز کرده و virtualenv را نصب کنید.

</div>

```sh
asabeneh@Asabeneh:~$ pip install virtualenv
```

<div dir="rtl">

داخل پوشه 30DaysOfPython یک پوشه به نام flask_project ایجاد کنید.

پس از نصب پکیج virtualenv به پوشه پروژه خود بروید و با نوشتن دستور زیر یک محیط مجازی ایجاد کنید:

برای مک/لینوکس:

</div>

```sh
asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ virtualenv venv

```

<div dir="rtl">

برای ویندوز:

</div>

```sh
C:\Users\User\Documents\30DaysOfPython\flask_project>python -m venv venv
```

<div dir="rtl">

من ترجیح می‌دهم پروژه جدید را venv بنامم، اما شما می‌توانید نام دیگری برای آن انتخاب کنید. بیایید با استفاده از دستور ls (یا dir برای خط فرمان ویندوز) بررسی کنیم که آیا venv ایجاد شده است.

</div>

```sh
asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ ls
venv/
```

<div dir="rtl">

بیایید با نوشتن دستور زیر در پوشه پروژه، محیط مجازی را فعال کنیم.

برای مک/لینوکس:

</div>

```sh
asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ source venv/bin/activate
```

<div dir="rtl">

فعال‌سازی محیط مجازی در ویندوز ممکن است در Windows Power shell و git bash متفاوت باشد.

برای Windows Power Shell:

</div>

```sh
C:\Users\User\Documents\30DaysOfPython\flask_project> venv\Scripts\activate
```

<div dir="rtl">

برای Windows Git bash:

</div>

```sh
C:\Users\User\Documents\30DaysOfPython\flask_project> venv\Scripts\. activate
```

<div dir="rtl">

پس از نوشتن دستور فعال‌سازی، دایرکتوری پروژه شما با venv شروع می‌شود. مثال زیر را ببینید.

</div>

```sh
(venv) asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$
```

<div dir="rtl">

حالا، بیایید با نوشتن `pip freeze` پکیج‌های موجود در این پروژه را بررسی کنیم. هیچ پکیجی را نخواهید دید.

ما قصد داریم یک پروژه کوچک فلسک انجام دهیم، بنابراین بیایید پکیج فلسک را در این پروژه نصب کنیم.

</div>

```sh
(venv) asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ pip install Flask
```

<div dir="rtl">

حالا، بیایید `pip freeze` را بنویسیم تا لیستی از پکیج‌های نصب شده در پروژه را ببینیم:

</div>

```sh
(venv) asabeneh@Asabeneh:~/Desktop/30DaysOfPython/flask_project$ pip freeze
Click==7.0
Flask==1.1.1
itsdangerous==1.1.0
Jinja2==2.10.3
MarkupSafe==1.1.1
Werkzeug==0.16.0
```

<div dir="rtl">

وقتی کارتان تمام شد، باید با استفاده از `deactivate` پروژه فعال را غیرفعال کنید.

</div>

```sh
(venv) asabeneh@Asabeneh:~/Desktop/30DaysOfPython$ deactivate
```

<div dir="rtl">

ماژول‌های لازم برای کار با فلسک نصب شده‌اند. اکنون، دایرکتوری پروژه شما برای یک پروژه فلسک آماده است. شما باید venv را در فایل .gitignore خود قرار دهید تا آن را به گیت‌هاب push نکنید.

</div>

---

<div dir="rtl" align="right">

**💡 نکته**

**روش استاندارد و بدون نیاز به نصب بسته اضافی (`venv`):**
در پایتون ۳.۳ به بعد، ماژول `venv` به‌صورت داخلی همراه خود پایتون نصب است و دیگر نیازی به نصب جداگانه `virtualenv` ندارید:

</div>

```bash
# ساخت محیط مجازی
python3 -m venv .venv

# فعال‌سازی در لینوکس / macOS
source .venv/bin/activate

# فعال‌سازی در ویندوز (PowerShell)
.venv\Scripts\Activate.ps1

# خروج از محیط مجازی
deactivate
```

<div dir="rtl" align="right">

**نکته Git:** حتماً نام پوشه `.venv/` را در فایل `.gitignore` قرار دهید تا داخل ریپازیتوری آپلود نشود.

</div>

---

<div dir="rtl">

## 💻 تمرین‌ها: روز ۲۳

۱. بر اساس مثال بالا، یک دایرکتوری پروژه با یک محیط مجازی ایجاد کنید.

🎉 تبریک! 🎉

</div>

---

<div align="center" dir="rtl">

[→ روز 22: وب اسکرپینگ (Web Scraping)](./22_web_scraping.md) · [🏠 فهرست دوره](../README.md) · [روز 24: آمار و NumPy ←](./24_statistics.md)

<br>

<sub>منبع اصلی: <a href="https://github.com/Asabeneh/30-Days-Of-Python">Asabeneh/30-Days-Of-Python</a> · بازنویسی، بهبود و زیباسازی فارسی برای یادگیری بهتر کاربران فارسی‌زبان</sub>

</div>
