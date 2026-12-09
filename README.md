# قالب موقع فندق — فندق مِراس النيل
**VIZORA · Hotel Website Template (Arabic, RTL)**

قالب موقع فندق كامل بالعربية، جاهز للنشر: ست صفحات، شريط بحث عن توفر الغرف، نظام حجز، لوحة إدارة للحجوزات، وبوابة ضيف — بلا أي مكتبة خارجية، وبسرعة تحميل أقل من ثانية.

A complete Arabic (RTL) hotel website template: six public pages, an availability search bar, a booking flow, an admin dashboard and a guest portal, with zero external dependencies.

| | |
| --- | --- |
| **معاينة مباشرة / Live preview** | https://volex960.github.io/hotel/ |
| **ديمو تفاعلي / Interactive demo** | https://volex960.github.io/hotel/demo/ |
| **لوحة الإدارة / Admin dashboard** | https://volex960.github.io/hotel/admin/ |
| **بوابة الضيف / Guest portal** | https://volex960.github.io/hotel/portal/ |
| **دليل التركيب** | [`INSTALL-ar.md`](INSTALL-ar.md) |
| **الترخيص** | VIZORA Commercial License v1.0 — [`LICENSE.md`](LICENSE.md) |

## بيانات دخول الديمو
| الدور | البريد | كلمة المرور |
| --- | --- | --- |
| مديرة الحجوزات | `admin@demo.com` | `demo1234` |
| ضيف (غرفة ٢٠٤) | `guest@demo.com` | `demo1234` |

الديمو يعمل في المتصفح فقط، ببيانات وهمية، ولا يحتاج خادمًا.

---

## ما يوجد داخل القالب

1. **الصفحة الرئيسية** — واجهة بإطلالة النيل، شريط بحث عن التوفر (تاريخ الوصول والمغادرة وعدد الضيوف ونوع الغرفة)، ثلاث فئات غرف مختارة، أربعة التزامات للفندق، يوم داخل الفندق، عروض الشهر، تقييم الضيوف، ودعوة للحجز.
2. **الغرف والأجنحة** — خمس فئات بالأسعار لليلة والمساحة والإطلالة (نيلية ٢٤٠٠ ج.م، حديقة ١٩٠٠، عائلي ٣٦٠٠، جناح نيلّي ٤٨٠٠، رئاسي ٩٥٠٠)، وجدول مقارنة بين الفئات.
3. **التجارب** — ست تجارب قابلة للحجز من الاستقبال: مطعم النخيل، مسبح السطح، سبا ومساج، رحلات الأقصر، قاعة الاجتماعات، خدمة الغرف.
4. **العروض** — ثلاثة عروض سارية بشروط مكتوبة (ثلاث ليالٍ + إفطار، ليلة شهر العسل، عطلة نهاية الأسبوع) وفقرة «ما تحتاج معرفته قبل الحجز».
5. **الحجز** — نموذج حجز كامل مع تحقق من البيانات وسياسة الإلغاء ومواعيد الوصول والمغادرة.
6. **تواصل معنا** — العنوان على كورنيش النيل، الهاتف والبريد، مواعيد الخدمات، ونموذج رسالة.
7. **لوحة الحجوزات** (`/admin/`) — نظرة عامة بمؤشرات اليوم وقائمة وصول، الحجوزات (بحث وتصفية وإضافة حجز)، حالة الغرف (١٢ غرفة بأربع حالات)، والضيوف المقيمون.
8. **بوابة الضيف** (`/portal/`) — تفاصيل الإقامة، خدمات الغرفة، طلبات الضيف، والفاتورة والرصيد المتبقي.
9. **صفحة الديمو** (`/demo/`) — الدخول إلى اللوحتين بضغطة واحدة، وبيانات الدخول ظاهرة على الصفحة.

## الملفات

```
index.html  rooms.html  experiences.html  offers.html  booking.html  contact.html
admin/index.html      لوحة الحجوزات (ديمو)
portal/index.html     بوابة الضيف (ديمو)
demo/index.html       صفحة الدخول للديمو
assets/css/style.css  تصميم الموقع
assets/css/dash.css   تصميم اللوحات
assets/js/main.js     حركة الموقع، شريط البحث، النماذج
assets/js/dash.js     منطق اللوحات (جلسة، بحث، إضافة حجز، تبديل الأقسام)
assets/img/           صور القالب + الأيقونة
INSTALL-ar.md         دليل التركيب خطوة بخطوة
LICENSE.md            الترخيص
```

## التقنية
HTML5 · CSS3 (متغيّرات، Grid، Flexbox) · JavaScript خالص (ES5 آمن للمتصفحات القديمة). **لا** jQuery، **لا** Bootstrap، **لا** خطوط أو أيقونات خارجية. الأيقونات SVG مضمّنة، والخطوط من نظام الزائر، فتفتح الصفحة فورًا حتى على شبكة ضعيفة.

## التخصيص في دقيقة
- الألوان: أول ١٦ سطرًا في `assets/css/style.css` (متغيّرات `:root`): `--brand` الفحمي، `--accent` الذهبي.
- النصوص: مباشرة في ملفات HTML.
- الصور: استبدل ما في `assets/img/` بنفس الأسماء.
- الأسعار: داخل `rooms.html` و`index.html` وفي بيانات الديمو في `assets/js/dash.js`.
- الشعار: نص «م» داخل `.brand__mark` — استبدله بصورة أو حرف آخر.

## ما لا يفعله القالب
- لا يشمل خادمًا أو قاعدة بيانات: اللوحات واجهات ديمو ببيانات في المتصفح، والتوفر غير مربوط بنظام حجوزات حقيقي.
- نموذج الحجز ونموذج التواصل يتحققان من البيانات ويعرضان رسالة نجاح، ولا يرسلان بريدًا أو يحفظان حجزًا حتى تربطهما بخدمة (الطريقة في دليل التركيب).
- لا يشمل بوابة دفع؛ دفع الرصيد في بوابة الضيف توضيحي.

## الترخيص
الاستخدام بموجب **VIZORA Commercial License v1.0** (ترخيص VIZORA التجاري، الإصدار ١٫٠) — النص الكامل في [`LICENSE.md`](LICENSE.md). للباقة الكاملة (تعديل واستخدام في أعمال العملاء) تواصل معنا.

## الدعم
لا يتضمن الشراء فترة دعم. لأي سؤال قبل الشراء، أو لأي دعم لاحق يُتفق عليه كتابةً: إيميل volex131@gmail.com.

---

### English summary
Six-page Arabic RTL hotel website (home, rooms, experiences, offers, booking, contact) with an availability search bar, plus an admin reservations dashboard and a guest portal, written in plain HTML/CSS/JS with no frameworks, no external fonts and no icon libraries. Demo logins are on `/demo/`. Install steps are in `INSTALL-ar.md` (Arabic). Licensed under the VIZORA commercial licence.
