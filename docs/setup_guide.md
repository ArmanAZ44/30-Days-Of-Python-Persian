<div dir="rtl">

# راهنمای نصب و آماده‌سازی محیط پایتون

[→ بازگشت به فهرست دوره](../README.md)

این راهنما به شما کمک می‌کند **پایتون ۳.۱۵.۳** (آخرین نسخه پایدار، منتشرشده در ۸ دسامبر ۲۰۲۶) و ویرایشگر VS Code را به‌درستی روی ویندوز، macOS یا لینوکس نصب و تنظیم کنید.

---

## ۱. نصب پایتون

### ویندوز (Windows)

1. به سایت رسمی [python.org/downloads](https://www.python.org/downloads/) بروید و **Python 3.15.3** (نسخه‌های رسمی ۶۴ بیتی ویندوز از مفسر سریع‌تر *tail-calling* بهره می‌برند) را دانلود کنید.
2. هنگام اجرای نصب‌کننده، **حتماً** تیک گزینه **`Add python.exe to PATH`** را در پایین صفحه اول فعال کنید.
3. روی **Install Now** کلیک کنید. (خبر خوب: از **Python 3.15** به بعد، **UTF-8** روی ویندوز هم انکودینگ پیش‌فرض است — PEP 686!)
4. پس از اتمام نصب، PowerShell یا Command Prompt را باز کنید و بزنید:

</div>

```powershell
python --version
pip --version
```

<div dir="rtl">

### لینوکس (Ubuntu / Debian)

</div>

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

<div dir="rtl">

### macOS

از [python.org/downloads](https://www.python.org/downloads/) نصب کنید یا با Homebrew:

</div>

```bash
brew install python
python3 --version
```

<div dir="rtl">

---

## ۲. تنظیم VS Code برای پایتون

1. [Visual Studio Code](https://code.visualstudio.com/) را نصب کنید.
2. از بخش Extensions (`Ctrl+Shift+X`) این افزونه‌های کاربردی را نصب کنید:
   - **Python** (Microsoft)
   - **Pylance** (Microsoft — تکمیل هوشمند و بررسی نوع‌ها)
   - **Ruff** (فرمت و خطایابی بسیار سریع کد پایتون)
   - **Jupyter** (اگر با نوت‌بوک‌های `.ipynb` کار می‌کنید)
3. برای ساخت فایل و اجرای آن: یک پوشه بسازید، فایل `hello.py` ایجاد کنید و کلید `F5` یا دکمه Run (▶) در بالا سمت راست را بزنید.

---

## ۳. استفاده صحیح از محیط مجازی (`venv`)

برای هر پروژه جدید یک محیط مجازی جداگانه بسازید تا کتابخانه‌های پروژه‌های مختلف با هم تداخل نداشته باشند:

</div>

```bash
# ساخت محیط مجازی
python3 -m venv .venv

# فعال‌سازی در لینوکس / macOS
source .venv/bin/activate

# فعال‌سازی در ویندوز (PowerShell)
.venv\Scripts\Activate.ps1

# غیرفعال‌سازی
deactivate
```

<div dir="rtl">

---

## ۴. نکات مهم UTF-8 و متن فارسی

- **در فایل‌ها:** همیشه `encoding="utf-8"` را در `open(...)` بنویسید.
- **در ترمینال ویندوز (اگر حروف فارسی ناخوانا شدند):** می‌توانید قبل از اجرا بنویسید:

</div>

```powershell
chcp 65001
set PYTHONUTF8=1
```

<div dir="rtl">

- **تذکر درباره RTL در ترمینال:** بسیاری از ترمینال‌ها حروف فارسی را جدا یا برعکس نمایش می‌دهند؛ این مشکل مربوط به **پایتون نیست** و مربوط به نمایشگر ترمینال است. خروجی در مرورگر، فایل‌ها، VS Code (در بخش‌هایی با پشتیبانی BiDi) یا ربات‌های تلگرام کاملاً صحیح ذخیره و نمایش داده می‌شود.

---

[→ رفتن به درس اول: مقدمه و شروع کار](../lessons/01_introduction.md)

</div>
