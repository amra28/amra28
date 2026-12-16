# راهنمای انتشار سریع پروفایل گیت‌هاب (در ۲ دقیقه)

این مخزن به‌صورت کامل برای پروفایل گیت‌هاب **امیرحسین ربیعی** طراحی شده است.

## گام ۱: ساخت مخزن پروفایل در گیت‌هاب
در گیت‌هاب یک مخزن **Public** دقیقاً هم‌نام با نام کاربری گیت‌هابت بساز (مثلاً اگر یوزرنیمت `Amirhosein-Rabei` است، نام مخزن باید دقیقاً `Amirhosein-Rabei` باشد).

## گام ۲: قرار دادن فایل PDF رزومه و تنظیم نام کاربری (اختیاری)
۱. فایل PDF رزومه‌ات را با نام دقیق زیر در پوشه `assets` کپی کن تا دکمه طلایی **Resume PDF** در پروفایلت مستقیماً رزومه را باز کند:
   `assets/Amirhosein-Rabei-Resume.pdf`

۲. در PowerShell این دستور را اجرا کن تا نام کاربری گیت‌هابت در تمام لینک‌ها ثبت شود (حتی اگر این مرحله را انجام ندهی، ورک‌فلو `activity.yml` به محض اولین Push به گیت‌هاب، به‌صورت **خودکار** نام کاربری‌ات را تشخیص می‌دهد و جایگزین می‌کند!):

```powershell
.\scripts\configure.ps1 -GitHubUsername "YOUR_GITHUB_USERNAME" -ResumePdfPath "C:\path\to\your-resume.pdf"
```

> **نکته مهم درباره نام ۳ مخزن عمومی Amara:**
> لینک کارت‌های ۳ پروژه عمومی روی اسلاگ‌های استاندارد داخل فایل‌های README خودشان تنظیم شده است:
> - `amara-gateway`
> - `amara-database-monitoring-performance-analyzer`
> - `amara-saas-management-system`
> اگر نام مخازن در گیت‌هابت تفاوت جزئی دارد (مثلاً با خط تیره یا حروف بزرگ)، کافی است لینک همان ۳ تگ `<a>` را در `README.md` ویرایش کنی.
> همچنین در خط ۷ فایل‌های `README.md` داخل پوشه `D:\Projects\Git hub` عبارت `__OWNER__` وجود دارد که بهتر است آن را هم به یوزرنیم گیت‌هابت تغییر دهی تا بج CI سبز شود.

## گام ۳: فعال‌سازی دسترسی GitHub Actions و Push
۱. در تنظیمات مخزن گیت‌هابت به مسیر **Settings → Actions → General → Workflow permissions** برو و گزینه **Read and write permissions** را انتخاب و Save کن.
۲. کدها را Push کن:

```powershell
git init
git branch -M main
git add .
git commit -m "feat: launch interactive architecture GitHub profile"
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/YOUR_GITHUB_USERNAME.git
git push -u origin main
```

## قابلیت‌های خودکار پس از Push:
- **ماتریس LED مشارکت‌ها (`activity.yml`):** بلافاصله پس از اولین Push و سپس هر شب ساعت ۰۳:۰۰ UTC اجرا می‌شود، آمار واقعی مشارکت‌هایت را می‌گیرد و بدون شلوغ کردن شاخه `main`، در شاخه `output` ذخیره می‌کند. (اگر می‌خواهی کامیت‌های مخازن **Private** هم در گراف LED شمرده شوند، یک Classic Personal Access Token با دسترسی `repo` و `read:user` بساز و در **Settings → Secrets → Actions** با نام `METRICS_TOKEN` ذخیره کن.)
- **API تعاملی و دیوار یادگاری زنده (`api.yml`):** هر بازدیدکننده یا مصاحبه‌کننده‌ای روی دکمه‌های `GET /amir/status`، `GET /amir/arch`، `GET /amir/hire` یا `POST /amir/wall` کلیک کند و Submit بزند، ربات ظرف چند ثانیه پاسخ JSON با هدرهای `AmaraGateway/10.0` می‌دهد، Issue را می‌بندد، و در صورت ارسال پیام در `POST /amir/wall`، نام کاربری و پیامش **به‌صورت زنده روی کارت SVG پروفایلت** نقش می‌بندد!
- **آواتار اختصاصی هماهنگ با پروفایل:** فایل `assets/avatar.svg` مونوگرام `AR` هماهنگ با گراف نودهای پروفایلت است؛ می‌توانی از آن خروجی PNG بگیری و تصویر پروفایل گیت‌هابت بگذاری.
