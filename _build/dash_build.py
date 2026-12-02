#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""مولّد لوحات فندق مِراس النيل: admin + guest portal + demo."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BRAND = "فندق مِراس النيل"


def shell(need, title, nav, body, topbar_title, user_name, user_role, user_initial, sub):
    nav_html = "".join(f'<a href="#{v}" data-view="{v}">{t}</a>' for v, t in nav)
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — {BRAND}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/css/dash.css">
</head>
<body style="visibility:hidden">
<div class="app">
  <aside class="side">
    <div class="side__brand">
      <span class="side__mark" aria-hidden="true">م</span>
      <span><b>{BRAND}</b><small>{sub}</small></span>
    </div>
    {nav_html}
    <div class="side__foot">
      <a href="../demo/index.html" data-logout>تسجيل الخروج</a>
      <a href="../index.html">موقع الفندق ↗</a>
    </div>
  </aside>
  <div class="side__backdrop"></div>
  <div class="main">
    <header class="topbar">
      <button class="burger-dash" type="button" aria-label="القائمة">☰</button>
      <h1 id="view-title">{topbar_title}</h1>
      <label class="search"><input type="search" placeholder="ابحث باسم الضيف أو رقم الحجز…" aria-label="بحث"></label>
      <div class="topbar__user">
        <span class="avatar" data-user-initial>{user_initial}</span>
        <span><b data-user-name>{user_name}</b><small data-user-role>{user_role}</small></span>
      </div>
    </header>
    <div class="content" data-shell="{need}" style="visibility:hidden">
{body}
    </div>
  </div>
</div>
<script src="../assets/js/dash.js"></script>
</body>
</html>
"""


BOOKINGS = [
    ("#MR-4821", "هاني شعبان", "غرفة نيلية ٢٠٤", "٢ – ٥ ديسمبر", "٣", "tag--ok", "مؤكد", "مباشر"),
    ("#MR-4820", "لينا مسعود", "جناح نيلّي ٥١٢", "٢ – ٧ ديسمبر", "٥", "tag--ok", "مؤكد", "Booking"),
    ("#MR-4819", "عمر فتحي", "جناح عائلي ٣٠٨", "٢ – ٤ ديسمبر", "٢", "tag--info", "وصل", "مباشر"),
    ("#MR-4818", "سارة عبد الله", "غرفة حديقة ١١٦", "٢ – ٣ ديسمبر", "١", "tag--ok", "مؤكد", "Expedia"),
    ("#MR-4817", "كريم مصطفى", "غرفة نيلية ٢١٠", "٢ – ٦ ديسمبر", "٤", "tag--warn", "لم يصل بعد", "مباشر"),
    ("#MR-4816", "نادية سمير", "غرفة حديقة ١٢٤", "١ – ٤ ديسمبر", "٣", "tag--ok", "مقيم", "مباشر"),
    ("#MR-4815", "طارق منير", "الجناح الرئاسي ٧٠١", "١ – ٥ ديسمبر", "٤", "tag--ok", "مقيم", "وكيل"),
    ("#MR-4814", "إيمان فؤاد", "غرفة نيلية ٢١٦", "٣٠ نوفمبر – ٣ ديسمبر", "٣", "tag--bad", "ملغي", "Booking"),
    ("#MR-4813", "يوسف عادل", "غرفة حديقة ١٢٠", "٣٠ نوفمبر – ٢ ديسمبر", "٢", "tag--ok", "مغادرة اليوم", "مباشر"),
    ("#MR-4812", "هدى مصطفى", "جناح نيلّي ٥٠٨", "٢٩ نوفمبر – ٣ ديسمبر", "٤", "tag--ok", "مقيم", "مباشر"),
]

ROOMS_STATUS = [
    ("١٠١", "غرفة حديقة", "مشغولة"), ("١٠٤", "غرفة حديقة", "متاحة"), ("١١٦", "غرفة حديقة", "تنظيف"),
    ("١٢٠", "غرفة حديقة", "مغادرة"), ("١٢٤", "غرفة حديقة", "مشغولة"), ("٢٠٤", "غرفة نيلية", "مشغولة"),
    ("٢١٠", "غرفة نيلية", "متاحة"), ("٢١٦", "غرفة نيلية", "صيانة"), ("٣٠٨", "جناح عائلي", "مشغولة"),
    ("٥٠٨", "جناح نيلّي", "مشغولة"), ("٥١٢", "جناح نيلّي", "متاحة"), ("٧٠١", "الجناح الرئاسي", "مشغولة"),
]


def admin_page():
    nav = [("overview", "نظرة عامة"), ("bookings", "الحجوزات"), ("rooms", "الغرف"), ("guests", "الضيوف")]
    rows = "\n".join(
        f"<tr><td>{rid}</td><td><b>{g}</b></td><td>{room}</td><td>{dates}</td><td>{n}</td>"
        f"<td><span class=\"tag {c}\">{s}</span></td><td>{src}</td></tr>"
        for rid, g, room, dates, n, c, s, src in BOOKINGS)
    arrivals = "\n".join(
        f"""<div class="tl"><div class="tl__time">٢ م</div><div><b>{g}</b><small>{room} · {n} ليالٍ</small></div>
        <span class="tag {c}">{s}</span></div>""" for rid, g, room, dates, n, c, s, src in BOOKINGS[:7])
    rooms_grid_all = "\n".join(
        f"""<div class="mini"><b>{num} — {typ}</b><p><span class="tag {'tag--ok' if st == 'متاحة' else 'tag--bad' if st in ('مشغولة', 'صيانة') else 'tag--warn'}">{st}</span></p></div>"""
        for num, typ, st in ROOMS_STATUS)
    rooms_grid = "\n".join(rooms_grid_all.split("\n")[:6])

    body = f"""
      <section data-panel="overview">
        <div class="page-title">
          <div><h2>صباح الخير، <span data-user-name>—</span></h2><p>الأربعاء ٢ ديسمبر ٢٠٢٦ — ١٨ وصولًا و١٢ مغادرة اليوم</p></div>
          <div class="toolbar"><button class="btn btn--ghost btn--sm">تصدير قائمة الوصول</button>
            <button class="btn btn--primary btn--sm" data-open-modal="modal-booking">+ حجز جديد</button></div>
        </div>
        <div class="kpis">
          <div class="kpi"><small>الوصول اليوم</small><b>١٨</b><span class="up">▲ ٤ عن أمس</span></div>
          <div class="kpi"><small>المغادرة اليوم</small><b>١٢</b><span class="down">▼ ٢ عن أمس</span></div>
          <div class="kpi"><small>نسبة الإشغال</small><b>٨٦٪</b><span class="up">▲ ٥٪ هذا الأسبوع</span></div>
          <div class="kpi"><small>متوسط سعر الليلة (ج.م)</small><b>٢٬٦٤٠</b><span class="up">▲ ١٢٠ ج.م</span></div>
        </div>
        <div class="two">
          <div class="panel">
            <div class="panel__head"><div><h3>وصول اليوم</h3><p>أول سبعة حجوزات — القائمة الكاملة في قسم الحجوزات</p></div>
              <a class="btn btn--ghost btn--sm" href="#bookings" data-view-link>عرض الكل</a></div>
            <div class="panel__body"><div class="timeline">{arrivals}</div></div>
          </div>
          <div class="panel">
            <div class="panel__head"><div><h3>حالة الغرف</h3><p>٦ غرف معروضة من ٤٨</p></div></div>
            <div class="panel__body"><div class="cards3" style="grid-template-columns:1fr">{rooms_grid}</div></div>
          </div>
        </div>
      </section>

      <section data-panel="bookings" hidden>
        <div class="page-title">
          <div><h2>الحجوزات</h2><p>كل الحجوزات النشطة والملغاة</p></div>
          <div class="toolbar">
            <div class="filters"><input type="search" placeholder="ابحث باسم أو رقم حجز…" data-filter="#bookings-table"></div>
            <button class="btn btn--primary btn--sm" data-open-modal="modal-booking">+ حجز جديد</button>
          </div>
        </div>
        <div class="panel">
          <div class="panel__head"><div><h3>الحجوزات</h3><p>١٠ حجوزات معروضة من ٦٤</p></div></div>
          <div class="panel__body" style="padding:0;overflow-x:auto">
            <table id="bookings-table">
              <thead><tr><th>رقم الحجز</th><th>الضيف</th><th>الغرفة</th><th>التواريخ</th><th>الليالي</th><th>الحالة</th><th>المصدر</th></tr></thead>
              <tbody>{rows}</tbody>
            </table>
          </div>
        </div>
      </section>

      <section data-panel="rooms" hidden>
        <div class="page-title"><div><h2>الغرف</h2><p>حالة الغرف اليوم — ٤٨ غرفة وجناحًا</p></div></div>
        <div class="panel">
          <div class="panel__head"><div><h3>حالة الغرف</h3><p>متاحة ٣ · مشغولة ٦ · تنظيف ١ · صيانة ١ · مغادرة ١</p></div></div>
          <div class="panel__body"><div class="cards3">{rooms_grid}</div></div>
        </div>
      </section>

      <section data-panel="guests" hidden>
        <div class="page-title">
          <div><h2>الضيوف المقيمون</h2><p>من في الفندق الآن ورصيد كل غرفة</p></div>
          <div class="filters"><input type="search" placeholder="ابحث باسم الضيف…" data-filter="#guests-table"></div>
        </div>
        <div class="panel">
          <div class="panel__head"><div><h3>الضيوف</h3><p>٥ ضيوف مقيمون الآن</p></div></div>
          <div class="panel__body" style="padding:0;overflow-x:auto">
            <table id="guests-table">
              <thead><tr><th>الضيف</th><th>الغرفة</th><th>الوصول</th><th>المغادرة</th><th>الرصيد</th></tr></thead>
              <tbody>
                <tr><td><b>طارق منير</b></td><td>٧٠١</td><td>١ ديسمبر</td><td>٥ ديسمبر</td><td><span class="tag tag--ok">مسدد</span></td></tr>
                <tr><td><b>هدى مصطفى</b></td><td>٥٠٨</td><td>٢٩ نوفمبر</td><td>٣ ديسمبر</td><td><span class="tag tag--ok">مسدد</span></td></tr>
                <tr><td><b>نادية سمير</b></td><td>١٢٤</td><td>١ ديسمبر</td><td>٤ ديسمبر</td><td><span class="tag tag--warn">٤٥٠ ج.م متبقية</span></td></tr>
                <tr><td><b>عمر فتحي</b></td><td>٣٠٨</td><td>٢ ديسمبر</td><td>٤ ديسمبر</td><td><span class="tag tag--ok">مسدد</span></td></tr>
                <tr><td><b>هاني شعبان</b></td><td>٢٠٤</td><td>٢ ديسمبر</td><td>٥ ديسمبر</td><td><span class="tag tag--warn">٧٥٠ ج.م متبقية</span></td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <div class="modal" id="modal-booking">
        <div class="modal__box">
          <h3>حجز جديد</h3>
          <form data-add-booking>
            <div class="field"><label for="bk-name">اسم الضيف</label><input id="bk-name" name="guest" required></div>
            <div class="field"><label for="bk-room">الغرفة</label>
              <select id="bk-room" name="room">
                <option>غرفة حديقة</option><option>غرفة نيلية</option><option>جناح عائلي</option>
                <option>جناح نيلّي</option><option>الجناح الرئاسي</option>
              </select></div>
            <div class="field"><label for="bk-nights">عدد الليالي</label><input id="bk-nights" name="nights" type="number" min="1" value="2" required></div>
            <div class="modal__acts">
              <button class="btn btn--primary btn--sm" type="submit">إضافة الحجز</button>
              <button class="btn btn--ghost btn--sm" type="button" data-close>إلغاء</button>
            </div>
          </form>
        </div>
      </div>
"""
    return shell("admin", "لوحة الحجوزات", nav, body, "نظرة عامة", "سلمى الجندي", "مديرة الحجوزات", "س", "لوحة الحجوزات — ديمو")


def guest_page():
    nav = [("stay", "إقامتي"), ("requests", "طلباتي"), ("bill", "فاتورتي")]
    body = f"""
      <section data-panel="stay">
        <div class="page-title">
          <div><h2>أهلًا، <span data-user-name>—</span></h2><p>غرفة ٢٠٤ — غرفة نيلية · حجز #MR-4821</p></div>
          <div class="toolbar"><a class="btn btn--primary btn--sm" href="../experiences.html">أضف تجربة</a></div>
        </div>
        <div class="kpis">
          <div class="kpi"><small>الوصول</small><b>٢ ديسمبر</b><span class="up">من ٢ م</span></div>
          <div class="kpi"><small>المغادرة</small><b>٥ ديسمبر</b><span class="up">حتى ١٢ م</span></div>
          <div class="kpi"><small>الليالي</small><b>٣</b><span class="up">إفطار مشمول</span></div>
          <div class="kpi"><small>الرصيد المتبقي</small><b>٧٥٠ ج.م</b><span class="down">يُسدد عند المغادرة</span></div>
        </div>
        <div class="two">
          <div class="panel">
            <div class="panel__head"><div><h3>تفاصيل الإقامة</h3><p>غرفة نيلية ٢٠٤ — الدور الثاني</p></div></div>
            <div class="panel__body">
              <div class="timeline">
                <div class="tl"><div class="tl__time">٢ م</div><div><b>تسجيل الوصول</b><small>الاستقبال — الدور الأرضي</small></div><span class="tag tag--ok">تم</span></div>
                <div class="tl"><div class="tl__time">٧ م</div><div><b>عشاء في مطعم النخيل</b><small>طاولة لشخصين — محجوزة</small></div><span class="tag tag--info">محجوز</span></div>
                <div class="tl"><div class="tl__time">١٢ م</div><div><b>تسجيل المغادرة</b><small>٥ ديسمبر — تأخير حتى ٤ م بـ ٣٠٠ ج.م</small></div><span class="tag tag--warn">قادم</span></div>
              </div>
            </div>
          </div>
          <div class="panel">
            <div class="panel__head"><div><h3>خدمات الغرفة</h3><p>مفتوحة ٢٤ ساعة</p></div></div>
            <div class="panel__body">
              <div class="cards3" style="grid-template-columns:1fr">
                <div class="mini"><b>واي فاي</b><p>الشبكة: Miras-Guest · كلمة السر في بطاقة الغرفة</p></div>
                <div class="mini"><b>الإفطار</b><p>٦:٣٠ – ١٠:٣٠ ص — الدور الأرضي</p></div>
                <div class="mini"><b>الاستقبال</b><p>‎+20 95 234 5678 — من أي هاتف في الغرفة: ٩</p></div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section data-panel="requests" hidden>
        <div class="page-title"><div><h2>طلباتي</h2><p>كل طلبات خدمة الغرف والخدمات الإضافية</p></div></div>
        <div class="panel">
          <div class="panel__head"><div><h3>سجل الطلبات</h3><p>٣ طلبات — ٩٦٠ ج.م تُضاف للفاتورة</p></div></div>
          <div class="panel__body" style="padding:0;overflow-x:auto">
            <table>
              <thead><tr><th>الوقت</th><th>الطلب</th><th>المبلغ</th><th>الحالة</th></tr></thead>
              <tbody>
                <tr><td>اليوم ٣:١٠ م</td><td>عشاء غرفة — سمك مشوي وسلطة</td><td>٤٨٠ ج.م</td><td><span class="tag tag--ok">تم</span></td></tr>
                <tr><td>اليوم ١١:٤٠ ص</td><td>غسيل وكي — ٤ قطع</td><td>٢٨٠ ج.م</td><td><span class="tag tag--ok">تم</span></td></tr>
                <tr><td>أمس ٩:٠٠ م</td><td>جلسة مساج ٦٠ دقيقة</td><td>٢٠٠ ج.م</td><td><span class="tag tag--ok">تم</span></td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <section data-panel="bill" hidden>
        <div class="page-title"><div><h2>فاتورتي</h2><p>تفاصيل الإقامة حتى اليوم</p></div></div>
        <div class="panel">
          <div class="panel__head"><div><h3>الفاتورة #MR-4821</h3><p>الرصيد المتبقي ٧٥٠ ج.م — يُسدد عند المغادرة</p></div></div>
          <div class="panel__body" style="padding:0;overflow-x:auto">
            <table>
              <thead><tr><th>البيان</th><th>التفصيل</th><th>المبلغ</th></tr></thead>
              <tbody>
                <tr><td>إقامة</td><td>غرفة نيلية ٢٠٤ × ٣ ليالٍ</td><td>٧٬٢٠٠ ج.م</td></tr>
                <tr><td>الإفطار</td><td>مشمول لشخصين</td><td>٠ ج.م</td></tr>
                <tr><td>خدمات الغرف</td><td>٣ طلبات</td><td>٩٦٠ ج.م</td></tr>
                <tr><td>ضريبة قيمة مضافة</td><td>١٤٪</td><td>١٬١٤٢ ج.م</td></tr>
                <tr><td><b>الإجمالي</b></td><td>مدفوع مقدمًا ٥٥٪</td><td><b>٩٬٣٠٢ ج.م</b></td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>
"""
    return shell("guest", "بوابة الضيف", nav, body, "إقامتي", "هاني شعبان", "ضيف — غرفة ٢٠٤", "ه", "بوابة الضيف — ديمو")


LOGIN_SCRIPT = """<script>
(function () {
  var users = {
    admin: { email: 'admin@demo.com', name: 'سلمى الجندي', role: 'مديرة الحجوزات', kind: 'admin' },
    guest: { email: 'guest@demo.com', name: 'هاني شعبان', role: 'ضيف — غرفة ٢٠٤', kind: 'guest' }
  };
  document.querySelectorAll('[data-login]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var who = btn.getAttribute('data-login');
      var u = users[who];
      u.at = Date.now();
      sessionStorage.setItem('miras-demo-session', JSON.stringify(u));
      window.location.href = who === 'admin' ? '../admin/index.html' : '../portal/index.html';
    });
  });
})();
</script>"""


def demo_page():
    login_script = LOGIN_SCRIPT
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ديمو القالب — {BRAND}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/css/dash.css">
<style>
  .hub{{min-height:100vh;display:grid;grid-template-columns:1fr 1fr}}
  .hub__side{{background:linear-gradient(150deg,#1c1712,#2f2a24 70%,#453b31);color:#f2ebdf;padding:clamp(28px,4vw,56px);display:flex;flex-direction:column;justify-content:center;gap:14px}}
  .hub__side h1{{font-family:Georgia,serif;font-weight:400;font-size:clamp(26px,3vw,38px)}}
  .hub__side p{{opacity:.86;max-width:42ch}}
  .hub__side ul{{margin:14px 0 0;padding:0;list-style:none;display:grid;gap:8px;font-size:14.5px;opacity:.9}}
  .hub__main{{display:grid;place-items:center;padding:clamp(22px,4vw,48px);background:var(--bg)}}
  .hub__cards{{width:min(100%,520px);display:grid;gap:14px}}
  .hcard{{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:20px;display:flex;align-items:center;gap:16px;box-shadow:var(--shadow)}}
  .hcard b{{display:block;font-size:16px}}
  .hcard small{{color:var(--muted);font-size:13px;display:block;margin-top:2px}}
  .hcard code{{background:var(--brand-soft);color:var(--brand-deep);border-radius:6px;padding:2px 7px;font-family:ui-monospace,monospace;font-size:12.5px;direction:ltr;display:inline-block;margin-top:6px}}
  .hcard__ico{{width:46px;height:46px;border-radius:13px;background:var(--accent-soft);color:var(--accent);display:grid;place-items:center;font-weight:800;flex:none}}
  .hcard .btn{{margin-inline-start:auto}}
  @media (max-width:900px){{.hub{{grid-template-columns:1fr}}.hub__side{{display:none}}}}
</style>
</head>
<body>
<div class="hub">
  <aside class="hub__side">
    <span class="auth__badge">ديمو تفاعلي · بيانات وهمية</span>
    <h1>قالب موقع فندق — مِراس النيل</h1>
    <p>جرّب الموقع كما يراه الضيف، ثم ادخل لوحة الحجوزات أو بوابة الضيف. كل البيانات وهمية وتحفظ في المتصفح فقط.</p>
    <ul>
      <li>✓ لوحة الحجوزات: وصول ومغادرة، إشغال، غرف، ضيوف.</li>
      <li>✓ بوابة الضيف: إقامته، طلباته، فاتورته.</li>
      <li>✓ دخول فوري بدون تسجيل — البيانات ظاهرة في البطاقات.</li>
    </ul>
  </aside>
  <main class="hub__main">
    <div class="hub__cards">
      <div class="hcard">
        <span class="hcard__ico">١</span>
        <div><b>لوحة الحجوزات</b><small>وصول اليوم وإضافة حجز</small><code>admin@demo.com / demo1234</code></div>
        <button class="btn btn--primary btn--sm" type="button" data-login="admin">دخول</button>
      </div>
      <div class="hcard">
        <span class="hcard__ico">٢</span>
        <div><b>بوابة الضيف</b><small>حساب الضيف هاني شعبان — غرفة ٢٠٤</small><code>guest@demo.com / demo1234</code></div>
        <button class="btn btn--primary btn--sm" type="button" data-login="guest">دخول</button>
      </div>
      <div class="hcard">
        <span class="hcard__ico">٣</span>
        <div><b>موقع الفندق</b><small>الرئيسية، الغرف، العروض، الحجز</small></div>
        <a class="btn btn--ghost btn--sm" href="../index.html">معاينة</a>
      </div>
      <p style="color:var(--muted);font-size:13px;text-align:center">بيانات الدخول ثابتة في نسخة الديمو فقط، وتحفظ الجلسة في هذا المتصفح.</p>
    </div>
  </main>
</div>
{login_script}
</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "admin" / "index.html").write_text(admin_page(), encoding="utf-8")
    (ROOT / "portal" / "index.html").write_text(guest_page(), encoding="utf-8")
    (ROOT / "demo" / "index.html").write_text(demo_page(), encoding="utf-8")
    print("wrote admin, portal, demo")
