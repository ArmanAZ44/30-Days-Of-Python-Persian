<div align="center">
  <img src="./assets/banner.png" alt="۳۰ روز یادگیری پایتون — نسخه فارسی بهبودیافته" width="100%" />

  <br><br>

  <a href="./lessons/01_introduction.md">
    <img src="https://img.shields.io/badge/Start-Day_01-2563EB?style=for-the-badge&logo=python&logoColor=white" alt="Start Day 01">
  </a>
  <img src="https://img.shields.io/badge/Python-3.15.3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.15.3">
  <img src="https://img.shields.io/badge/Language-Persian-10B981?style=for-the-badge" alt="Language: Persian">
  <img src="https://img.shields.io/badge/Lessons-30_Days-F59E0B?style=for-the-badge" alt="30 Lessons">
  <a href="https://github.com/Asabeneh/30-Days-Of-Python">
    <img src="https://img.shields.io/badge/Source-Asabeneh%2F30--Days--Of--Python-181717?style=for-the-badge&logo=github" alt="Source: Asabeneh/30-Days-Of-Python">
  </a>
</div>

<br>

<div dir="rtl">

## درباره این دوره

**«۳۰ روز یادگیری پایتون — نسخه فارسی بهبودیافته»** یک راهنمای جامع، رایگان و قدم‌به‌قدم برای یادگیری زبان برنامه‌نویسی پایتون از سطح مبتدی تا کاربردی (وب، تحلیل داده، دیتابیس و API) است. این ریپازیتوری **صرفاً به زبان فارسی** سازمان‌دهی شده و بر اساس پروژه محبوب [Asabeneh/30-Days-Of-Python](https://github.com/Asabeneh/30-Days-Of-Python) بازنویسی، اصلاح، به‌روزرسانی و زیباسازی شده است.

<table width="100%">
<tr>
<td dir="rtl" align="right">

**💡 نکته مهم:** این چالش را می‌توانید در ۳۰ روز، ۶۰ روز یا ۱۰۰ روز تمام کنید. مهم **پیوستگی روزانه و انجام تمرین‌ها** است، نه سرعت تمام کردن!

</td>
</tr>
</table>

---

## چه بهبودهایی در این نسخه فارسی انجام شده است؟

در مقایسه با ترجمه اولیه موجود در ریپازیتوری مرجع، این نسخه با هدف ایجاد یک تجربه آموزشی بسیار بهتر برای کاربران فارسی‌زبان اصلاح و تکمیل شده است:

| حوزه | وضعیت قبلی | بهبود در این نسخه |
| :--- | :--- | :--- |
| **چیدمان فارسی (RTL)** | متن‌ها و علائم نگارشی در هم ریخته، نماد `<<<` به‌جای `>>>` | چیدمان استاندارد `dir="rtl"` برای متن‌های فارسی در کنار نمایش **LTR دقیق** برای بلوک‌های کد |
| **رفع خطاهای نگارشی و Markdown** | بیش از ۲۰ بلوک کد باز/چسبیده، HTML شکسته‌شده، تیترهای چسبیده | بررسی خودکار همه ۳۰ درس: **۱۰۰٪ بلوک‌های کد متوازن**، لینک‌های داخلی سالم و فهرست مطالب دقیق |
| **تصاویر و نمودارها** | نمودارهای قدیمی انگلیسی (با غلط املایی و فلگ‌های JS در Regex) و حذف ۱۳ نمودار در روزهای ۲ تا ۶ | **بازگردانی و بازطراحی ۲۹ تصویر و پوستر آموزشی تمام‌فارسی** با تم تیره یکپارچه و فونت وزیرمتن (شامل پوسترهای **پایتون ۳.۱۵.۳** و **۳.۱۴**) |
| **به‌روزرسانی فنی (Python 3.15.3)** | ارجاع به Python 3.7، تابع حذف‌شده `file()`، API مرده و Heroku | به‌روزرسانی کامل به **Python 3.15.3**: `lazy import` (PEP 810)، `UTF-8` پیش‌فرض (PEP 686)، `frozendict` (PEP 814)، `sentinel` (PEP 661)، Unpacking در Comprehension (PEP 798)، پروفایلر Tachyon (PEP 799) و همه امکانات ۳.۱۴ (`t-strings`، ارزیابی تأخیری Type Hints، `except A, B:`، `compression.zstd`) |
| **امنیت و کدنویسی درست** | رشته اتصال دارای رمز نمونه در MongoDB، نبود `encoding='utf-8'` | جایگزینی با متغیر محیطی `os.environ.get('MONGODB_URI')` و اصلاح پروژه نمونه Flask |
| **محتوای ویژه فارسی‌زبانان** | فقط ترجمه تحت‌اللفظی متن انگلیسی | افزودن **نرمال‌سازی حروف فارسی**، **تاریخ شمسی (`jdatetime`)**، **Regex فارسی و شماره موبایل ایران** و نکته **UTF-8** |
| **ساختار تمیز و سبک** | پوشه‌های متعدد زبان‌های دیگر + حدود ۵۴ مگابایت داده بلااستفاده | **فقط فارسی**، حذف کامل تبلیغات و اسپانسرها، نگه‌داری فقط داده‌های مورد نیاز |
| **منابع کمک‌آموزشی اضافه** | موجود نبود | افزودن [راهنمای نصب](./docs/setup_guide.md)، [برگه تقلب جامع](./docs/cheatsheet.md) و [واژه‌نامه فارسی](./docs/glossary.md) |

---

## نقشه راه یادگیری

<p align="center">
  <img src="./assets/roadmap.png" alt="نقشه راه ۳۰ روزه یادگیری پایتون" width="100%" />
</p>

## جدید در پایتون ۳.۱۵.۳

<p align="center">
  <img src="./assets/python_315_features.png" alt="۶ ویژگی شاخص پایتون ۳.۱۵.۳" width="100%" />
</p>

## نمونه تصویرسازی‌های آموزشی اختصاصی

<p align="center">
  <img src="./assets/data_structures.png" alt="مقایسه ۴ ساختار داده اصلی پایتون" width="100%" />
</p>

---

## فهرست کامل درس‌ها (۳۰ روز)

### فصل ۱ — مبانی و ساختمان‌های داده پایه (روز ۱ تا ۷)

| روز | عنوان درس | مباحث کلیدی |
| :---: | :--- | :--- |
| ۰۱ | [مقدمه و شروع کار](./lessons/01_introduction.md) | نصب پایتون، شل تعاملی، VS Code، سینتکس، تورفتگی، کامنت‌ها و انواع داده |
| ۰۲ | [متغیرها و توابع داخلی](./lessons/02_variables_builtin_functions.md) | `print`، `input`، `type`، `len`، تبدیل نوع (Casting) و قوانین نام‌گذاری |
| ۰۳ | [عملگرها](./lessons/03_operators.md) | عملگرهای حسابی، انتساب، مقایسه‌ای، منطقی، عضویت و هویت |
| ۰۴ | [رشته‌ها (Strings)](./lessons/04_strings.md) | برش، قالب‌بندی (`f-string`)، متدهای رشته و نرمال‌سازی متن فارسی |
| ۰۵ | [لیست‌ها (Lists)](./lessons/05_lists.md) | اندیس مثبت/منفی، برش، افزودن، حذف، مرتب‌سازی و کپی مستقل |
| ۰۶ | [تاپل‌ها (Tuples)](./lessons/06_tuples.md) | مجموعه‌های تغییرناپذیر (Immutable) و کاربردهای عملی |
| ۰۷ | [مجموعه‌ها (Sets)](./lessons/07_sets.md) | اعضای یکتا، اجتماع، اشتراک، تفاضل و حذف تکراری‌ها |

### فصل ۲ — کنترل جریان، حلقه‌ها و توابع (روز ۸ تا ۱۴)

| روز | عنوان درس | مباحث کلیدی |
| :---: | :--- | :--- |
| ۰۸ | [دیکشنری‌ها (Dictionaries)](./lessons/08_dictionaries.md) | کلید-مقدار، دسترسی ایمن با `get()`، ادغام با `\|` و متدهای کاربردی |
| ۰۹ | [دستورات شرطی](./lessons/09_conditionals.md) | `if`، `elif`، `else`، عملگر سه‌تایی و ساختار `match-case` |
| ۱۰ | [حلقه‌ها (Loops)](./lessons/10_loops.md) | حلقه‌های `while` و `for`، دستورات `break`/`continue`، `enumerate` و `zip` |
| ۱۱ | [توابع (Functions)](./lessons/11_functions.md) | تعریف تابع، پارامترها، `*args`/`**kwargs`، Type Hints و Docstring |
| ۱۲ | [ماژول‌ها (Modules)](./lessons/12_modules.md) | `import`، ماژول‌های داخلی (`os`، `sys`، `math`، `random`) و ساختار `if __name__ == "__main__":` |
| ۱۳ | [List Comprehension و lambda](./lessons/13_list_comprehension.md) | نوشتن خلاصه لیست‌ها و توابع ناشناس `lambda` |
| ۱۴ | [توابع مرتبه بالا و دکوراتورها](./lessons/14_higher_order_functions.md) | `map`، `filter`، `reduce`، Closure و Decorator با `functools.wraps` |

### فصل ۳ — ابزارهای حرفه‌ای و شیءگرایی (روز ۱۵ تا ۲۱)

| روز | عنوان درس | مباحث کلیدی |
| :---: | :--- | :--- |
| ۱۵ | [خطاها و عیب‌یابی در پایتون](./lessons/15_python_type_errors.md) | شناخت انواع خطاها و روش صحیح خواندن Traceback |
| ۱۶ | [تاریخ و زمان در پایتون](./lessons/16_python_datetime.md) | `datetime`، `strftime`، منطقه زمانی و **تقویم شمسی (`jdatetime`)** |
| ۱۷ | [مدیریت استثناءها](./lessons/17_exception_handling.md) | `try / except / else / finally`، Unpacking و ترکیب لیست‌ها |
| ۱۸ | [عبارات باقاعده (Regex)](./lessons/18_regular_expressions.md) | ماژول `re`، استخراج الگو، **متن فارسی و شماره موبایل ایران** |
| ۱۹ | [کار با فایل‌ها](./lessons/19_file_handling.md) | خواندن و نوشتن TXT، JSON، CSV، XML و نکته حیاتی `encoding="utf-8"` |
| ۲۰ | [مدیریت بسته‌ها با pip](./lessons/20_python_package_manager.md) | نصب بسته‌ها، `requests`، ساخت پکیج و آشنایی با `uv` |
| ۲۱ | [کلاس‌ها و شیءگرایی (OOP)](./lessons/21_classes_and_objects.md) | کلاس، شیء، سازنده، متدها، وراثت و `@dataclass` |

### فصل ۴ — وب، علم داده، دیتابیس و API (روز ۲۲ تا ۳۰)

| روز | عنوان درس | مباحث کلیدی |
| :---: | :--- | :--- |
| ۲۲ | [وب اسکرپینگ (Web Scraping)](./lessons/22_web_scraping.md) | دریافت HTML با `requests`، تحلیل با BeautifulSoup و اخلاق اسکرپینگ |
| ۲۳ | [محیط مجازی (Virtual Environment)](./lessons/23_virtual_environment.md) | ایزوله‌سازی پروژه‌ها با `python -m venv .venv` و `.gitignore` |
| ۲۴ | [آمار و NumPy](./lessons/24_statistics.md) | محاسبات عددی، آرایه‌ها، جبر خطی و آمار توصیفی |
| ۲۵ | [تحلیل داده با Pandas](./lessons/25_pandas.md) | `Series`، `DataFrame`، خواندن CSV و پاک‌سازی داده |
| ۲۶ | [توسعه وب با Flask](./lessons/26_python_web.md) | مسیریابی، قالب‌های Jinja2، فرم‌ها و گزینه‌های مدرن انتشار |
| ۲۷ | [پایتون و MongoDB](./lessons/27_python_with_mongodb.md) | عملیات CRUD با PyMongo 4.x و امنیت متغیرهای محیطی |
| ۲۸ | [آشنایی با API و HTTP](./lessons/28_API.md) | پروتکل HTTP، درخواست/پاسخ، هدرها، ابزارهای تست API و REST |
| ۲۹ | [ساخت REST API با Flask](./lessons/29_building_API.md) | پیاده‌سازی سرویس کامل `GET / POST / PUT / DELETE` با Flask و MongoDB |
| ۳۰ | [جمع‌بندی و مسیر ادامه یادگیری](./lessons/30_conclusions.md) | نقشه راه تخصصی (بک‌اند، داده، ربات‌ها، DevOps) و ۵ عادت طلایی |

---

## راهنماها و منابع تکمیلی

- **[راهنمای نصب و آماده‌سازی محیط](./docs/setup_guide.md)** — نصب Python و VS Code در ویندوز، macOS و لینوکس + تنظیمات UTF-8
- **[برگه تقلب جامع پایتون](./docs/cheatsheet.md)** — مرجع فشرده و سریع همه سینتکس‌ها و متدهای پرکاربرد
- **[واژه‌نامه فارسی اصطلاحات پایتون](./docs/glossary.md)** — ترجمه روان و توضیح ساده ۵۵ اصطلاح کلیدی
- **[پوشه مثال‌های آماده (`examples/`)](./examples)** — شامل `helloworld.py`، `mymodule.py`، `mypackage/` و وب‌اپ Flask 3.x
- **[پوشه داده‌ها (`data/`)](./data)** و **[فایل‌های نمونه (`files/`)](./files)** — تمام فایل‌های تمرینی مورد اشاره در درس‌ها

---

## نحوه استفاده محلی از ریپازیتوری

</div>

```bash
git clone https://github.com/ArmanAZ44/30-Days-Of-Python-Persian.git
cd 30-Days-Of-Python-Persian
python3 examples/helloworld.py
```

<div dir="rtl">

---

## منبع اصلی و سپاس‌گزاری

این پروژه بر پایه اثر ارزشمند و محبوب **[30-Days-Of-Python](https://github.com/Asabeneh/30-Days-Of-Python)** نوشته **Asabeneh Yetayeh** تهیه شده است و بخش‌هایی از ترجمه اولیه آن از پوشه فارسی ریپازیتوری اصلی (با مشارکت مترجمان داوطلب جامعه متن‌باز) بازبینی، اصلاح، به‌روزرسانی و تکمیل شده‌اند.

- نویسنده اصلی: **Asabeneh Yetayeh** — [Asabeneh/30-Days-Of-Python](https://github.com/Asabeneh/30-Days-Of-Python)
- جزئیات کامل درباره منبع و تغییرات انجام‌شده: [ATTRIBUTION.md](./ATTRIBUTION.md)

## مشارکت در بهبود دوره

اگر غلط املایی، توضیح نامفهوم یا راهکار بهتری برای یادگیری کاربران فارسی‌زبان پیدا کردید، با خوشحالی از Issue یا Pull Request شما استقبال می‌کنیم! راهنمای مشارکت را در [CONTRIBUTING.md](./CONTRIBUTING.md) بخوانید.

---

<p align="center">
  ساخته‌شده با علاقه برای جامعه برنامه‌نویسان فارسی‌زبان · کدنویسی لذت‌بخش!
</p>

</div>

> Tip: Before starting the lessons, run `python3 --version` to confirm Python is installed. If the command is not found, see the [setup guide](./docs/setup_guide.md).


> Tip: Run the example scripts from the repository root folder so relative paths to `data/` and `files/` resolve correctly.

