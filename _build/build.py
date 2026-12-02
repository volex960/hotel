#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مولّد صفحات موقع فندق مِراس النيل — VIZORA hotel template."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BRAND = "فندق مِراس النيل"
BRAND_EN = "MIRAS EL NIL HOTEL"
CITY = "الأقصر"

NAV = [("index.html", "الرئيسية"), ("rooms.html", "الغرف والأجنحة"), ("experiences.html", "التجارب"),
       ("offers.html", "العروض"), ("booking.html", "احجز"), ("contact.html", "تواصل معنا")]

ROOMS = [
    ("غرفة نيلية", "غرفة-نيلية", "٢٤٠٠", "٣٢ م² · سرير كينج · إطلالة على النيل", "room-nile.jpg",
     "سرير كينج، شرفة بإطلالة على النيل، حمام رخامي، ميني بار، واي فاي، إفطار مفتوح."),
    ("غرفة حديقة", "غرفة-حديقة", "١٩٠٠", "٢٨ م² · سريران · إطلالة على الحديقة", "room-garden.jpg",
     "سريران منفصلان، إطلالة على حديقة النخيل، مكتب عمل، حمام بدش مطري، إفطار مفتوح."),
    ("جناح نيلّي", "جناح-نيلي", "٤٨٠٠", "٦٤ م² · غرفة نوم وصالة · شرفة واسعة", "suite.jpg",
     "صالة مستقلة، شرفة واسعة على النيل، خدمة غرف ٢٤ ساعة، إفطار وعشاء، دخول مجاني للسبا."),
    ("جناح عائلي", "جناح-عائلي", "٣٦٠٠", "٥٢ م² · غرفتان متصلتان · ٤ أفراد", "room-garden.jpg",
     "غرفتان متصلتان بسرير كينج وسريرين، حمامان، ثلاجة صغيرة، إفطار مفتوح للأربعة."),
    ("الجناح الرئاسي", "الجناح-الرئاسي", "٩٥٠٠", "١١٠ م² · صالة استقبال · تراس خاص", "suite.jpg",
     "تراس خاص بإطلالة ١٨٠ درجة، صالة استقبال، غرفة طعام، خدمة بتلر، سيارة من المطار."),
]

EXPERIENCES = [
    ("مطعم النخيل", "مأكولات مصرية معاصرة من مطبخنا المفتوح، عشاء من ٧ م إلى ١١ م.", "dining.jpg"),
    ("مسبح السطح", "مسبح مدفأ على السطح بإطلالة على النيل، مفتوح من ٧ ص إلى ٨ م.", "pool.jpg"),
    ("سبا ومساج", "جلسات مساج بالزيوت الطبيعية، ساونا، وغرفة بخار — بحجز مسبق.", "dining.jpg"),
    ("رحلات الأقصر", "جولات الكرنك ووادي الملوك مع مرشد خاص، وبالونة الهواء عند الفجر.", "hero.jpg"),
    ("قاعة اجتماعات", "قاعة لـ ٤٠ شخصًا بشاشة عرض وضيافة قهوة، وإيجار نصف يوم.", "dining.jpg"),
    ("خدمة الغرف", "٢٤ ساعة، قائمة كاملة من المطبخ، وتوصيل في ٣٠ دقيقة.", "room-nile.jpg"),
]

OFFERS = [
    ("ثلاث ليالٍ + إفطار", "خصم ١٥٪", "احجز ٣ ليالٍ أو أكثر في أي غرفة نيلية أو حديقة، واحصل على خصم ١٥٪ وإفطار مفتوح لشخصين.",
     "room-nile.jpg"),
    ("ليلة شهر العسل", "ترقية مجانية", "جناح نيلّي بسعر غرفة، مع سلة فواكه وشمع وعشاء خاص على الشرفة — لليلتين على الأقل.",
     "suite.jpg"),
    ("عطلة نهاية الأسبوع", "الليلة الثالثة مجانًا", "من الخميس إلى الأحد: احجز ليلتين واحصل على الثالثة مجانًا مع تأخير الخروج حتى ٤ م.",
     "pool.jpg"),
]

REVIEWS = [
    ("الإطلالة على النيل من الشرفة تستحق السعر وحدها. الفطور متنوع والخدمة سريعة.", "هاني ش.", "القاهرة", "٥"),
    ("الغرفة نظيفة جدًا، والمسبح على السطح كان أفضل جزء في الرحلة. الموقع قريب من الكرنك.", "لينا م.", "الإسكندرية", "٥"),
    ("حجزت جناحًا عائليًا، والأطفال ارتاحوا. المطعم يحتاج تنويعًا أكثر في العشاء.", "عمر ف.", "المنصورة", "٤"),
]

FAQ = [
    ("ما مواعيد تسجيل الوصول والمغادرة؟", "تسجيل الوصول من ٢ م، والمغادرة حتى ١٢ م. تأخير المغادرة حتى ٤ م متاح مقابل ٣٠٠ ج.م حسب التوفر."),
    ("هل الإفطار مشمول؟", "نعم، إفطار مفتوح مشمول في كل الغرف والأجنحة، من ٦:٣٠ ص إلى ١٠:٣٠ ص."),
    ("هل يوجد نقل من المطار؟", "نعم، سيارة خاصة من مطار الأقصر إلى الفندق بـ ٤٥٠ ج.م للرحلة، وتُحجز مع الحجز أو قبل الوصول بيوم."),
    ("هل الفندق مناسب للأطفال؟", "نعم، الجناح العائلي يتسع لأربعة، ونوفّر سرير أطفال مجانًا عند الطلب، ومسبح للأطفال بعمق ٤٠ سم."),
    ("ما سياسة الإلغاء؟", "إلغاء مجاني حتى ٤٨ ساعة قبل الوصول. بعد ذلك تُحسب ليلة واحدة. في المواسم والعروض الخاصة تُطبق شروط الإلغاء المكتوبة في العرض."),
]

HOURS = [("الاستقبال", "٢٤ ساعة"), ("الإفطار", "٦:٣٠ ص – ١٠:٣٠ ص"), ("مطعم النخيل", "٧ م – ١١ م"),
         ("المسبح", "٧ ص – ٨ م"), ("السبا", "١٠ ص – ١٠ م")]


def head(title, desc, page, solid=False):
    nav_html = "".join('<a href="%s"%s>%s</a>' % (h, ' class="is-on"' if h == page else '', t) for h, t in NAV)
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add("js");if(/(?:\\?|&)anim=off/.test(location.search))document.documentElement.classList.add("no-anim");</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — {BRAND}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body data-page="{page}">
<a class="sr" href="#main">تخطَّ إلى المحتوى</a>
<header class="hdr{' is-solid' if solid else ''}" data-hdr>
  <div class="wrap hdr__in">
    <a class="brand" href="index.html">
      <span class="brand__mark" aria-hidden="true">م</span>
      <span><b>{BRAND}</b><small>{BRAND_EN}</small></span>
    </a>
    <button class="burger" type="button" aria-label="القائمة" data-burger>☰</button>
    <nav class="nav" aria-label="التنقل الرئيسي">{nav_html}</nav>
    <a class="btn btn--accent" href="booking.html">احجز الآن</a>
  </div>
</header>
<main id="main">
"""


def foot():
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""</main>
<footer class="foot">
  <div class="wrap">
    <div class="foot__grid">
      <div>
        <div class="brand" style="color:#fff;margin-bottom:14px"><span class="brand__mark" aria-hidden="true">م</span>
          <span><b>{BRAND}</b><small style="letter-spacing:2.4px">{BRAND_EN}</small></span></div>
        <p>فندق ٥ نجوم على كورنيش النيل في الأقصر: ٤٨ غرفة وجناحًا، مطعم، مسبح على السطح، وسبا.</p>
      </div>
      <div><b>الصفحات</b>{links}</div>
      <div><b>الغرف</b>
        <a href="rooms.html">غرفة نيلية</a><a href="rooms.html">غرفة حديقة</a>
        <a href="rooms.html">جناح نيلّي</a><a href="rooms.html">جناح عائلي</a>
      </div>
      <div><b>تواصل</b>
        <a href="tel:+20952345678">‎+20 95 234 5678</a>
        <a href="mailto:stay@miraselnil.com">stay@miraselnil.com</a>
        <a href="contact.html">كورنيش النيل، الأقصر</a>
      </div>
    </div>
    <div class="foot__end">
      <span>© ٢٠٢٦ {BRAND} — كل الحقوق محفوظة.</span>
      <span>قالب VIZORA · نسخة تجريبية للعرض</span>
    </div>
  </div>
</footer>
<script src="assets/js/main.js"></script>
</body>
</html>
"""


def bookbar():
    return """<form class="bookbar" data-bookbar aria-label="بحث عن غرفة">
      <div class="field"><label for="in">تاريخ الوصول</label><input id="in" name="checkin" type="date" required></div>
      <div class="field"><label for="out">تاريخ المغادرة</label><input id="out" name="checkout" type="date" required></div>
      <div class="field"><label for="guests">عدد الضيوف</label>
        <select id="guests" name="guests"><option>ضيف واحد</option><option selected>ضيفان</option><option>٣ ضيوف</option><option>٤ ضيوف</option><option>٥ ضيوف وأكثر</option></select></div>
      <div class="field"><label for="rtype">نوع الغرفة</label>
        <select id="rtype" name="room"><option>أي غرفة متاحة</option><option>غرفة نيلية</option><option>غرفة حديقة</option><option>جناح نيلّي</option><option>جناح عائلي</option><option>الجناح الرئاسي</option></select></div>
      <button class="btn btn--accent" type="submit">تحقق من التوفر</button>
    </form>"""


def room_cards(limit=3):
    out = []
    for name, slug, price, meta, img, desc in ROOMS[:limit]:
        out.append(f"""<article class="room" data-reveal>
  <img class="room__img" src="assets/img/{img}" alt="{name}" loading="lazy">
  <div class="room__body">
    <h3>{name}</h3>
    <div class="room__meta"><span>{meta.split(' · ')[0]}</span><span>{meta.split(' · ')[1]}</span></div>
    <p style="color:var(--muted);font-size:14px">{desc}</p>
    <div class="room__price"><div><b>{price} ج.م</b> <small>/ الليلة</small></div>
      <a class="btn btn--line" href="booking.html">احجز</a></div>
  </div></article>""")
    return "\n".join(out)


def all_rooms():
    out = []
    for name, slug, price, meta, img, desc in ROOMS:
        out.append(f"""<article class="room" data-reveal>
  <img class="room__img" src="assets/img/{img}" alt="{name}" loading="lazy">
  <div class="room__body">
    <h3>{name}</h3>
    <div class="room__meta">{'<span>'.join([''] + meta.split(' · '))}</span></div>
    <p style="color:var(--muted);font-size:14px">{desc}</p>
    <div class="room__price"><div><b>{price} ج.م</b> <small>/ الليلة · إفطار مشمول</small></div>
      <a class="btn btn--line" href="booking.html">احجز</a></div>
  </div></article>""")
    return "\n".join(out)


def experience_cards(limit=4):
    out = []
    for name, desc, img in EXPERIENCES[:limit]:
        out.append(f"""<article class="room" data-reveal>
  <img class="room__img" src="assets/img/{img}" alt="{name}" loading="lazy">
  <div class="room__body"><h3>{name}</h3><p style="color:var(--muted);font-size:14px">{desc}</p></div>
</article>""")
    return "\n".join(out)


def offer_cards():
    out = []
    for name, tag, desc, img in OFFERS:
        out.append(f"""<a class="offer" href="booking.html" data-reveal>
  <img src="assets/img/{img}" alt="{name}" loading="lazy">
  <div class="offer__body"><small>{tag}</small><b>{name}</b><p>{desc}</p></div></a>""")
    return "\n".join(out)


def review_cards():
    out = []
    for text, who, city, stars in REVIEWS:
        out.append(f"""<article class="rev" data-reveal>
  <div class="stars" aria-label="{stars} من ٥">{'★' * int(stars)}</div>
  <p style="margin-top:10px">«{text}»</p>
  <div class="rev__who"><div class="rev__ph" aria-hidden="true">{who[0]}</div><div><b>{who}</b><small>{city}</small></div></div>
</article>""")
    return "\n".join(out)


def faq_block():
    return '<div class="faq">' + "".join(f"<details data-reveal><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ) + "</div>"


# ------------------------------------------------------------------ index
def page_index():
    s = head("الرئيسية", "فندق مِراس النيل — ٤٨ غرفة وجناحًا على كورنيش النيل في الأقصر، بمطعم ومسبح على السطح وسبا.", "index.html")
    s += f"""
<section class="hero">
  <img class="hero__bg" src="assets/img/hero.jpg" alt="تراس الفندق المطل على النيل" fetchpriority="high">
  <div class="wrap hero__in">
    <span class="hero__eyebrow">الأقصر · كورنيش النيل · ٥ نجوم</span>
    <h1>ليلة على النيل،<br>وصباح يبدأ من الشرفة.</h1>
    <p class="lead">٤٨ غرفة وجناحًا بإطلالة على النيل أو حديقة النخيل، مطعم مفتوح حتى ١١ م، مسبح على السطح، وسبا. الحجز مباشر من الموقع بأفضل سعر.</p>
    {bookbar()}
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head" data-reveal>
      <div><div class="kicker">الغرف والأجنحة</div><h2>غرفة تناسب رحلتك</h2>
        <p>من غرفة حديقة لضيفين إلى جناح رئاسي بتراس ١٨٠ درجة. كل الأسعار لليلة وتشمل الإفطار والواي فاي.</p></div>
      <a class="btn btn--line" href="rooms.html">كل الغرف والأسعار</a>
    </div>
    <div class="rooms">{room_cards(3)}</div>
  </div>
</section>

<section class="sec sec--cream">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">لماذا مِراس النيل</div><h2>أربعة أشياء نلتزم بها</h2></div></div>
    <div class="feats">
      <article class="feat" data-reveal><div class="feat__ico" aria-hidden="true">◈</div><h3>إطلالة مضمونة</h3><p>كل غرفة لها نافذة أو شرفة على النيل أو الحديقة، ونؤكد نوع الإطلالة في تأكيد الحجز.</p></article>
      <article class="feat" data-reveal><div class="feat__ico" aria-hidden="true">☾</div><h3>هدوء فعلي</h3><p>الغرف المطلة على الحديقة بعيدة عن الكورنيش، ونضع الضيوف في الأدوار العليا عند الطلب.</p></article>
      <article class="feat" data-reveal><div class="feat__ico" aria-hidden="true">✦</div><h3>إفطار حتى ١٠:٣٠</h3><p>إفطار مفتوح مصري وعالمي، وقائمة طهي مباشر، ومكان مخصص للأطفال.</p></article>
      <article class="feat" data-reveal><div class="feat__ico" aria-hidden="true">⟳</div><h3>إلغاء مرن</h3><p>إلغاء مجاني حتى ٤٨ ساعة قبل الوصول على الأسعار العادية، مكتوب في صفحة الحجز.</p></article>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head" data-reveal>
      <div><div class="kicker">التجارب</div><h2>يومك داخل الفندق</h2><p>مطعم ومسبح وسبا ورحلات — كل شيء يمكن حجزه من الاستقبال أو من بوابة الضيف.</p></div>
      <a class="btn btn--line" href="experiences.html">كل التجارب</a>
    </div>
    <div class="rooms">{experience_cards(3)}</div>
  </div>
</section>

<section class="sec sec--cream">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">عروض الفندق</div><h2>ثلاثة عروض سارية هذا الشهر</h2>
      <p>الأسعار المعروضة هي أسعار الليلة قبل الخصم. الشروط مكتوبة في كل عرض ولا تُجمع مع عروض أخرى.</p></div>
      <a class="btn btn--line" href="offers.html">تفاصيل العروض</a></div>
    <div class="offers">{offer_cards()}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">آراء الضيوف</div><h2>٤٫٧ من ٥ من ٦٤٢ تقييمًا</h2></div></div>
    <div class="revs">{review_cards()}</div>
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    <div class="cta" data-reveal>
      <img src="assets/img/pool.jpg" alt="">
      <div><h2>غرفتان متاحتان هذا الأسبوع</h2>
        <p>أفضل سعر متاح عند الحجز المباشر من الموقع، مع إلغاء مجاني حتى ٤٨ ساعة قبل الوصول.</p></div>
      <a class="btn btn--accent" href="booking.html">احجز الآن</a>
    </div>
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">أسئلة شائعة</div><h2>قبل الحجز</h2></div></div>
    {faq_block()}
  </div>
</section>
"""
    return s + foot()


# ------------------------------------------------------------------ rooms
def page_rooms():
    s = head("الغرف والأجنحة", "أسعار الغرف والأجنحة في فندق مِراس النيل بالأقصر مع تفاصيل كل غرفة.", "rooms.html", solid=True)
    s += f"""
<section class="sec" style="padding-top:120px">
  <div class="wrap">
    <div class="sec-head" data-reveal>
      <div><div class="kicker">الغرف والأجنحة</div><h2>خمس فئات، كل الأسعار لليلة</h2>
        <p>الأسعار تشمل الإفطار المفتوح والواي فاي وضريبة الغرفة. تُضاف ١٤٪ ضريبة قيمة مضافة عند الدفع.</p></div>
    </div>
    <div class="rooms">{all_rooms()}</div>
  </div>
</section>

<section class="sec sec--cream">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">مقارنة</div><h2>ما الفرق بين الفئات؟</h2></div></div>
    <div class="card" style="overflow-x:auto">
      <table class="tbl">
        <thead><tr><th>الفئة</th><th>المساحة</th><th>الأفراد</th><th>الإطلالة</th><th>الإفطار</th><th>السعر / ليلة</th></tr></thead>
        <tbody>
          <tr><td>غرفة نيلية</td><td>٣٢ م²</td><td>٢</td><td>النيل</td><td>مشمول</td><td>٢٬٤٠٠ ج.م</td></tr>
          <tr><td>غرفة حديقة</td><td>٢٨ م²</td><td>٢</td><td>الحديقة</td><td>مشمول</td><td>١٬٩٠٠ ج.م</td></tr>
          <tr><td>جناح نيلّي</td><td>٦٤ م²</td><td>٣</td><td>النيل</td><td>مشمول + عشاء</td><td>٤٬٨٠٠ ج.م</td></tr>
          <tr><td>جناح عائلي</td><td>٥٢ م²</td><td>٤</td><td>الحديقة</td><td>مشمول</td><td>٣٬٦٠٠ ج.م</td></tr>
          <tr><td>الجناح الرئاسي</td><td>١١٠ م²</td><td>٤</td><td>النيل ١٨٠°</td><td>مشمول + بتلر</td><td>٩٬٥٠٠ ج.م</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>
"""
    return s + foot()


# ------------------------------------------------------------------ experiences
def page_experiences():
    s = head("التجارب", "مطعم ومسبح وسبا ورحلات الأقصر داخل فندق مِراس النيل.", "experiences.html", solid=True)
    cards = "\n".join(f"""<article class="room" data-reveal>
  <img class="room__img" src="assets/img/{img}" alt="{n}" loading="lazy">
  <div class="room__body"><h3>{n}</h3><p style="color:var(--muted);font-size:14px">{d}</p></div></article>""" for n, d, img in EXPERIENCES)
    s += f"""
<section class="sec" style="padding-top:120px">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">التجارب</div><h2>ست تجارب يمكن حجزها من الاستقبال</h2>
      <p>كل تجربة لها مواعيد وقائمة أسعار مستقلة، ويمكن إضافتها إلى فاتورة الغرفة.</p></div></div>
    <div class="rooms">{cards}</div>
  </div>
</section>

<section class="sec sec--cream">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">مواعيد التشغيل</div><h2>كل شيء في مكان واحد</h2></div></div>
    <div class="card" style="max-width:640px">
      <table class="tbl">
        <thead><tr><th>الخدمة</th><th>المواعيد</th></tr></thead>
        <tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in HOURS)}</tbody>
      </table>
    </div>
  </div>
</section>
"""
    return s + foot()


# ------------------------------------------------------------------ offers
def page_offers():
    s = head("العروض", "عروض فندق مِراس النيل: ثلاث ليالٍ بخصم، ليلة شهر عسل، وعطلة نهاية الأسبوع.", "offers.html", solid=True)
    s += f"""
<section class="sec" style="padding-top:120px">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">العروض</div><h2>ثلاثة عروض، شروط واضحة</h2>
      <p>العروض سارية حتى ٣١ ديسمبر ٢٠٢٦، حسب التوفر، ولا تُجمع مع عروض أخرى.</p></div></div>
    <div class="offers" style="grid-template-columns:1fr 1fr 1fr">{offer_cards()}</div>
  </div>
</section>

<section class="sec sec--cream">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><div class="kicker">الشروط</div><h2>ما تحتاج معرفته قبل الحجز</h2></div></div>
    <div class="faq">
      <details data-reveal><summary>هل يمكن الجمع بين عرضين؟</summary><p>لا. يُطبق عرض واحد لكل حجز، ونحسب لك الأفضل عند الحجز.</p></details>
      <details data-reveal><summary>ما سياسة الإلغاء على العروض؟</summary><p>إلغاء مجاني حتى ٧ أيام قبل الوصول في عروض المواسم، وحتى ٤٨ ساعة في بقية العروض. المكتوب في تأكيد الحجز هو المعتمد.</p></details>
      <details data-reveal><summary>هل العروض متاحة في الأعياد؟</summary><p>عرض نهاية الأسبوع لا يُطبق في الأعياد الرسمية ولا في ليلة رأس السنة.</p></details>
    </div>
  </div>
</section>
"""
    return s + foot()


# ------------------------------------------------------------------ booking
def page_booking():
    s = head("احجز", "احجز غرفتك في فندق مِراس النيل بالأقصر مباشرة من الموقع.", "booking.html", solid=True)
    room_opts = "".join(f'<option>{n} — {p} ج.م / ليلة</option>' for n, _, p, _, _, _ in ROOMS)
    s += f"""
<section class="sec" style="padding-top:120px">
  <div class="wrap" style="display:grid;grid-template-columns:1.15fr .85fr;gap:30px;align-items:start">
    <div class="card" data-reveal>
      <h1 style="font-size:30px">احجز إقامتك</h1>
      <p style="color:var(--muted);margin-top:8px">املأ البيانات وسيصلك تأكيد بالتوفر والسعر النهائي في خلال ساعة عمل.</p>
      <form style="margin-top:22px" data-book-form>
        <div class="grid2">
          <div class="field"><label for="bin">تاريخ الوصول</label><input id="bin" name="checkin" type="date" required></div>
          <div class="field"><label for="bout">تاريخ المغادرة</label><input id="bout" name="checkout" type="date" required></div>
        </div>
        <div class="grid2">
          <div class="field"><label for="bguests">عدد الضيوف</label>
            <select id="bguests"><option>ضيف واحد</option><option selected>ضيفان</option><option>٣ ضيوف</option><option>٤ ضيوف</option></select></div>
          <div class="field"><label for="broom">نوع الغرفة</label><select id="broom">{room_opts}</select></div>
        </div>
        <div class="grid2">
          <div class="field"><label for="bname">الاسم بالكامل</label><input id="bname" required placeholder="مثال: هاني شعبان"></div>
          <div class="field"><label for="bphone">الموبايل</label><input id="bphone" type="tel" required inputmode="tel" placeholder="01xxxxxxxxx"></div>
        </div>
        <div class="field"><label for="bnotes">طلبات خاصة (سرير أطفال، دور عالٍ، نقل من المطار)</label><textarea id="bnotes" rows="3"></textarea></div>
        <button class="btn btn--primary btn--block" type="submit">إرسال طلب الحجز</button>
        <div class="note" data-book-note>تم استلام طلبك. في النسخة التجريبية لا يُرسل شيء — في النسخة الكاملة يصل الطلب إلى لوحة الحجوزات.</div>
      </form>
    </div>
    <aside style="display:grid;gap:14px">
      <div class="card" data-reveal><h3 style="font-size:17px">سياسة الحجز</h3>
        <p style="color:var(--muted);font-size:14px;margin-top:8px">تأكيد فوري بالتوفر، ودفعة مقدمة ٢٥٪ عند الحجز. الباقي عند الوصول.</p></div>
      <div class="card" data-reveal><h3 style="font-size:17px">الإلغاء</h3>
        <p style="color:var(--muted);font-size:14px;margin-top:8px">إلغاء مجاني حتى ٤٨ ساعة قبل الوصول. بعد ذلك تُحسب ليلة واحدة.</p></div>
      <div class="card" data-reveal><h3 style="font-size:17px">الوصول والمغادرة</h3>
        <p style="color:var(--muted);font-size:14px;margin-top:8px">الوصول من ٢ م، والمغادرة حتى ١٢ م. تأخير المغادرة حتى ٤ م بـ ٣٠٠ ج.م حسب التوفر.</p></div>
      <div class="card" data-reveal><h3 style="font-size:17px">تحتاج مساعدة؟</h3>
        <p style="color:var(--muted);font-size:14px;margin-top:8px">اتصل بالاستقبال على ‎+20 95 234 5678 — متاح ٢٤ ساعة.</p></div>
    </aside>
  </div>
</section>
"""
    return s + foot()


# ------------------------------------------------------------------ contact
def page_contact():
    s = head("تواصل معنا", "عنوان فندق مِراس النيل ومواعيد الخدمات وطرق التواصل.", "contact.html", solid=True)
    s += f"""
<section class="sec" style="padding-top:120px">
  <div class="wrap" style="display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:start">
    <div data-reveal>
      <h1 style="font-size:clamp(28px,3.4vw,40px)">تواصل معنا</h1>
      <p style="color:var(--muted);margin-top:12px">للحجز أو الاستفسار عن العروض أو تنظيم مناسبة — الاستقبال متاح ٢٤ ساعة.</p>
      <div class="card" style="margin-top:22px">
        <h3 style="font-size:17px">العنوان</h3>
        <p style="color:var(--muted);font-size:14.5px;margin-top:6px">كورنيش النيل، أمام معبد الأقصر، الأقصر ٨٥٩٥١ — مصر.</p>
      </div>
      <div class="card" style="margin-top:14px">
        <h3 style="font-size:17px">الهاتف والبريد</h3>
        <p style="color:var(--muted);font-size:14.5px;margin-top:6px">
          <a href="tel:+20952345678" style="color:var(--accent-2);font-weight:700">‎+20 95 234 5678</a><br>
          <a href="mailto:stay@miraselnil.com" style="color:var(--accent-2);font-weight:700">stay@miraselnil.com</a></p>
      </div>
      <div class="card" style="margin-top:14px">
        <h3 style="font-size:17px">مواعيد الخدمات</h3>
        <table class="tbl" style="margin-top:8px">
          <tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in HOURS)}</tbody>
        </table>
      </div>
    </div>
    <div class="card" data-reveal>
      <h2 style="font-size:22px">أرسل رسالة</h2>
      <form style="margin-top:16px" data-contact-form>
        <div class="field"><label for="cname">الاسم</label><input id="cname" required></div>
        <div class="field"><label for="cphone">الموبايل</label><input id="cphone" type="tel" required inputmode="tel"></div>
        <div class="field"><label for="cmsg">رسالتك</label><textarea id="cmsg" rows="4" required></textarea></div>
        <button class="btn btn--primary btn--block" type="submit">إرسال</button>
        <div class="note" data-contact-note>تم استلام رسالتك. في النسخة التجريبية لا يُرسل شيء — في النسخة الكاملة يُربط النموذج بخدمة بريد.</div>
      </form>
    </div>
  </div>
</section>
"""
    return s + foot()


PAGES = {
    "index.html": page_index,
    "rooms.html": page_rooms,
    "experiences.html": page_experiences,
    "offers.html": page_offers,
    "booking.html": page_booking,
    "contact.html": page_contact,
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        (ROOT / name).write_text(fn(), encoding="utf-8")
        print("wrote", name)
