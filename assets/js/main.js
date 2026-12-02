/* ==========================================================================
   فندق مِراس النيل — سكربت الموقع
   JavaScript خالص، بدون أي مكتبة خارجية.
   ========================================================================== */
(function () {
  'use strict';

  var noAnim = /(?:\?|&)anim=off/.test(window.location.search) ||
               document.documentElement.classList.contains('no-anim');

  /* ---------- 1. ظهور العناصر عند التمرير ---------- */
  var items = document.querySelectorAll('[data-reveal]');
  if (noAnim || !('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  }

  /* ---------- 2. الهيدر عند التمرير ---------- */
  var hdr = document.querySelector('[data-hdr]');
  if (hdr && !hdr.classList.contains('is-solid')) {
    var onScroll = function () {
      hdr.classList.toggle('is-solid', window.scrollY > 60);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- 3. قائمة الموبايل ---------- */
  var burger = document.querySelector('[data-burger]');
  if (burger) {
    burger.addEventListener('click', function () {
      document.body.classList.toggle('nav-open');
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () { document.body.classList.remove('nav-open'); });
    });
  }

  /* ---------- 4. تواريخ الحجز ---------- */
  function iso(d) {
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  }
  var today = new Date();
  var tomorrow = new Date(today.getTime() + 86400000);
  ['in', 'bin'].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) { el.min = iso(today); el.value = iso(today); }
  });
  ['out', 'bout'].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) { el.min = iso(tomorrow); el.value = iso(tomorrow); }
  });

  /* ---------- 5. شريط البحث ينقل إلى صفحة الحجز ---------- */
  var bar = document.querySelector('[data-bookbar]');
  if (bar) {
    bar.addEventListener('submit', function (e) {
      e.preventDefault();
      var q = new URLSearchParams();
      q.set('in', bar.querySelector('[name=checkin]').value);
      q.set('out', bar.querySelector('[name=checkout]').value);
      q.set('guests', bar.querySelector('[name=guests]').value);
      q.set('room', bar.querySelector('[name=room]').value);
      window.location.href = 'booking.html?' + q.toString();
    });
  }

  /* ---------- 6. تعبئة صفحة الحجز من الرابط ---------- */
  var params = new URLSearchParams(window.location.search);
  if (params.get('in')) { var bi = document.getElementById('bin'); if (bi) bi.value = params.get('in'); }
  if (params.get('out')) { var bo = document.getElementById('bout'); if (bo) bo.value = params.get('out'); }
  if (params.get('guests')) {
    var bg = document.getElementById('bguests');
    if (bg) { Array.prototype.forEach.call(bg.options, function (o) { if (o.text === params.get('guests')) bg.value = o.value; }); }
  }
  if (params.get('room')) {
    var br = document.getElementById('broom');
    if (br) { Array.prototype.forEach.call(br.options, function (o) { if (o.text.indexOf(params.get('room')) === 0) br.value = o.value; }); }
  }

  /* ---------- 7. نموذج الحجز ---------- */
  var bookForm = document.querySelector('[data-book-form]');
  if (bookForm) {
    bookForm.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!bookForm.checkValidity()) { bookForm.reportValidity(); return; }
      var note = document.querySelector('[data-book-note]');
      if (note) { note.classList.add('is-on'); note.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
      bookForm.reset();
    });
  }

  /* ---------- 8. نموذج التواصل ---------- */
  var contactForm = document.querySelector('[data-contact-form]');
  if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!contactForm.checkValidity()) { contactForm.reportValidity(); return; }
      var note = document.querySelector('[data-contact-note]');
      if (note) note.classList.add('is-on');
      contactForm.reset();
    });
  }
})();
