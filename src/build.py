# -*- coding: utf-8 -*-
"""Build the Goldoni 30-screen HTML prototype, page files and Figma-ready index."""
import base64
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import SPRITE, icon, fa
from screens_a import (s01_splash, s02_onboarding_1, s03_onboarding_2, s04_pre_login_home,
                       s05_login, s06_login_error, s07_signup, s08_forgot_password,
                       s09_otp_verify, s10_reset_password, s11_reset_success)
from screens_b import (s12_home_logged_in, s13_categories, s14_category_list, s15_search,
                       s16_search_results, s17_search_empty, s18_filters)
from screens_c import (s19_product_detail, s20_product_reviews, s21_cart, s22_cart_empty,
                       s23_checkout, s24_payment_success)
from screens_d import (s25_profile, s26_orders, s27_order_detail, s28_wishlist,
                       s29_addresses, s30_logout_confirm)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, "pages")

SCREENS = [
    ("01-splash", "اسپلش", s01_splash),
    ("02-onboarding-1", "معرفی ۱ — گیاه سالم", s02_onboarding_1),
    ("03-onboarding-2", "معرفی ۲ — نگهداری و آبیاری", s03_onboarding_2),
    ("04-pre-login-home", "خانهٔ مهمان (قبل از ورود)", s04_pre_login_home),
    ("05-login", "ورود به حساب", s05_login),
    ("06-login-error", "خطای ورود", s06_login_error),
    ("07-signup", "ثبت‌نام کاربر جدید", s07_signup),
    ("08-forgot-password", "فراموشی رمز عبور", s08_forgot_password),
    ("09-otp-verify", "کد تأیید ۵ رقمی", s09_otp_verify),
    ("10-reset-password", "تعیین رمز عبور جدید", s10_reset_password),
    ("11-reset-success", "تغییر رمز موفق", s11_reset_success),
    ("12-home-logged-in", "خانه (بعد از ورود)", s12_home_logged_in),
    ("13-categories", "دسته‌بندی‌ها", s13_categories),
    ("14-category-list", "لیست محصولات دسته", s14_category_list),
    ("15-search", "جست‌وجو", s15_search),
    ("16-search-results", "نتایج جست‌وجو", s16_search_results),
    ("17-search-empty", "جست‌وجوی بی‌نتیجه", s17_search_empty),
    ("18-filters", "فیلترها", s18_filters),
    ("19-product-detail", "جزئیات محصول", s19_product_detail),
    ("20-product-reviews", "نظرات خریداران", s20_product_reviews),
    ("21-cart", "سبد خرید", s21_cart),
    ("22-cart-empty", "سبد خرید خالی", s22_cart_empty),
    ("23-checkout", "تکمیل سفارش", s23_checkout),
    ("24-payment-success", "سفارش موفق", s24_payment_success),
    ("25-profile", "پروفایل کاربری", s25_profile),
    ("26-orders", "سفارش‌های من", s26_orders),
    ("27-order-detail", "جزئیات و پیگیری سفارش", s27_order_detail),
    ("28-wishlist", "علاقه‌مندی‌ها", s28_wishlist),
    ("29-addresses", "مدیریت آدرس‌ها", s29_addresses),
    ("30-logout-confirm", "تأیید خروج از حساب", s30_logout_confirm),
]

GROUPS = [
    (1, "پیش از ورود و شروع", "۴ صفحه", "01-splash", "04-pre-login-home"),
    (2, "ورود، ثبت‌نام و فراموشی رمز", "۷ صفحه", "05-login", "11-reset-success"),
    (3, "کشف محصول بعد از ورود", "۷ صفحه", "12-home-logged-in", "18-filters"),
    (4, "محصول، سبد و پرداخت", "۶ صفحه", "19-product-detail", "24-payment-success"),
    (5, "حساب کاربری، سفارش‌ها و خروج", "۶ صفحه", "25-profile", "30-logout-confirm"),
]


def fa2(n):
    return fa(f"{n:02d}")


def screen_num(sid):
    return int(sid.split("-", 1)[0])


def screen_title(sid):
    for s in SCREENS:
        if s[0] == sid:
            return s[1]
    return sid


def group_of(sid):
    n = screen_num(sid)
    if n <= 4:
        return 1
    if n <= 11:
        return 2
    if n <= 18:
        return 3
    if n <= 24:
        return 4
    return 5


def build_inline_css():
    with open(os.path.join(ROOT, "assets", "styles.css"), encoding="utf-8") as f:
        css = f.read()
    with open(os.path.join(ROOT, "assets", "fonts", "Vazirmatn.woff2"), "rb") as f:
        font_b64 = base64.b64encode(f.read()).decode("ascii")
    css = css.replace('url("fonts/Vazirmatn.woff2") format("woff2")',
                      'url("data:font/woff2;base64,' + font_b64 + '") format("woff2")')
    return css


def build_proto_js():
    with open(os.path.join(ROOT, "assets", "proto.txt"), encoding="utf-8") as f:
        return f.read()


def image_data_uris():
    out = {}
    assets = os.path.join(ROOT, "assets")
    for fn in os.listdir(assets):
        if fn.lower().endswith(".webp"):
            with open(os.path.join(assets, fn), "rb") as f:
                out[fn] = "data:image/webp;base64," + base64.b64encode(f.read()).decode("ascii")
    return out


def page_html(sid, title, fragment, css_inline, js_inline, assets_js=""):
    stamp = f"{fa2(screen_num(sid))} · {title}"
    return f'''<!doctype html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=390, initial-scale=1, maximum-scale=1">
  <title>گُلدونی — {stamp}</title>
  <style>
{css_inline}
  </style>
</head>
<body class="standalone">
{SPRITE}
<main class="screen" data-screen="{sid}" aria-label="گُلدونی — {title}">
{fragment}
</main>
{assets_js}
<script>
{js_inline}
</script>
</body>
</html>
'''


def sidebar_html():
    out = []
    for gnum, gtitle, grange, first, last in GROUPS:
        g_screens = [s for s in SCREENS if group_of(s[0]) == gnum]
        items = []
        for sid, title, _ in g_screens:
            idx = [s[0] for s in SCREENS].index(sid)
            items.append(f'<button type="button" class="side-item" data-index="{idx}"><b>{fa2(screen_num(sid))}</b><span>{title}</span></button>')
        out.append(f'''<div class="side-group">
          <div class="side-group-title"><i>{fa(gnum)}</i> {gtitle} · {grange}</div>
          {''.join(items)}
        </div>''')
    return "\n".join(out)


def build_index(frags):
    templates = []
    for sid, title, _ in SCREENS:
        templates.append(f'<template id="tpl-{sid}">{frags[sid]}</template>')
    screens_js = []
    for i, (sid, title, _) in enumerate(SCREENS):
        g = group_of(sid)
        gtitle = [x[1] for x in GROUPS if x[0] == g][0]
        screens_js.append('{"id":"%s","num":%d,"title":"%s","group":%d,"groupTitle":"%s"}' % (sid, screen_num(sid), title, g, gtitle))
    groups_js = []
    for gnum, gtitle, grange, _, _ in GROUPS:
        groups_js.append('{"num":%d,"title":"%s","range":"%s"}' % (gnum, gtitle, grange))
    return f'''<!doctype html>
<html lang="fa" dir="rtl" data-wide>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>گُلدونی | پروتوتایپ ۳۰ صفحه</title>
  <style>
@@CSS_INLINE@@
  </style>
</head>
<body class="deck">
{SPRITE}
<header class="deck-top">
  <button type="button" class="tb-btn menu-toggle" id="menu-toggle" aria-label="فهرست صفحه‌ها">{icon("grid", "sm")}<span>فهرست ۳۰ صفحه</span></button>
  <div class="deck-title">
    <span class="brand-mark">{icon("brand")}</span>
    <div><h1>گُلدونی | پروتوتایپ ۳۰ صفحه</h1><p>فروشگاه گل و گیاه آپارتمانی · ۳۹۰×۸۴۴ · فارسی RTL</p></div>
  </div>
  <div class="deck-tools">
    <div class="mode-switch" role="tablist" aria-label="نوع نمایش">
      <button type="button" class="mode-btn active" data-mode="phone" role="tab">{icon("phone", "sm")} نمایش گوشی</button>
      <button type="button" class="mode-btn" data-mode="board" role="tab">{icon("grid", "sm")} بوم فیگما</button>
    </div>
  </div>
</header>

<div class="deck-layout">
  <aside class="deck-side" id="deck-side" aria-label="نقشهٔ صفحه‌ها">
    <div class="side-head">
      <strong>نقشهٔ ۳۰ صفحه</strong>
      <span id="side-counter">۱ از ۳۰</span>
      <button type="button" class="icon-btn plain side-close" id="side-close" aria-label="بستن فهرست">{icon("x", "sm")}</button>
    </div>
    <div class="side-progress"><i id="side-progress"></i></div>
    {sidebar_html()}
    <div class="side-legend">
      <strong>راهنمای تست پروتوتایپ</strong>
      روی دکمه‌های واقعی داخل گوشی بزن؛ جریان‌ها وصل‌اند. رمز درست برای تست ورود: <code>123456</code> — هر رمز دیگری صفحهٔ «خطای ورود» را نشان می‌دهد.
    </div>
  </aside>
  <div class="side-scrim" id="side-scrim"></div>

  <main class="deck-main" id="view-phone">
    <div class="deck-toolbar">
      <button type="button" class="tb-btn" id="prev-btn">{icon("arrow-right", "sm")} قبلی</button>
      <div class="tb-label"><strong id="tb-title"></strong><span id="tb-meta"></span></div>
      <span class="tb-count" id="tb-count"></span>
      <button type="button" class="tb-btn" id="next-btn">بعدی {icon("arrow-left", "sm")}</button>
    </div>
    <div class="phone-stage">
      <div class="phone-frame">
        <span class="phone-notch" aria-hidden="true"></span>
        <span class="phone-side-btn a" aria-hidden="true"></span>
        <span class="phone-side-btn b" aria-hidden="true"></span>
        <div class="screen" id="live-screen"></div>
      </div>
    </div>
  </main>

  <section class="board-wrap" id="view-board" hidden aria-label="بوم ۳۰ فریم">
    <div class="board-head">
      <div><h2>بوم ۳۰ فریم گُلدونی</h2><p>مثل بوم فیگما، همهٔ صفحه‌ها یک‌جا دیده می‌شن. روی هر فریم بزن تا در نمای گوشی باز شود.</p></div>
      <span class="badge badge-soft">۵ گروه · ۳۰ صفحه</span>
    </div>
    <div id="board-groups"></div>
  </section>
</div>

<div class="deck-toast" id="deck-toast"></div>
{''.join(templates)}
<script>window.__GOLDONI_ASSETS = @@ASSETS_JSON@@;</script>
<script>
@@PROTO_JS@@
</script>
<script>
(function () {{
  var SCREENS = [{','.join(screens_js)}];
  var GROUPS = [{','.join(groups_js)}];
  var faDigits = ['۰','۱','۲','۳','۴','۵','۶','۷','۸','۹'];
  function fa(n) {{ return String(n).replace(/[0-9]/g, function (d) {{ return faDigits[+d]; }}); }}
  function fa2(n) {{ return n < 10 ? '۰' + fa(n) : fa(n); }}
  var current = 0;
  var live = document.getElementById('live-screen');
  var tbTitle = document.getElementById('tb-title');
  var tbMeta = document.getElementById('tb-meta');
  var tbCount = document.getElementById('tb-count');
  var prevBtn = document.getElementById('prev-btn');
  var nextBtn = document.getElementById('next-btn');
  var sideItems = Array.prototype.slice.call(document.querySelectorAll('.side-item'));
  var progress = document.getElementById('side-progress');
  var sideCounter = document.getElementById('side-counter');

  function closeSide() {{ document.body.classList.remove('side-open'); }}

  var phoneFrame = document.querySelector('.phone-frame');
  var phoneStage = document.querySelector('.phone-stage');
  var deckToolbar = document.querySelector('.deck-toolbar');
  function fitPhone() {{
    if (window.innerWidth > 460 || document.getElementById('view-phone').hidden) {{
      phoneFrame.style.transform = '';
      phoneStage.style.height = '';
      return;
    }}
    var top = deckToolbar.getBoundingClientRect().bottom + 4;
    var avail = window.innerHeight - top - 6;
    if (avail <= 0) return;
    var scale = Math.min(1, avail / 844);
    phoneFrame.style.transform = 'scale(' + scale.toFixed(4) + ')';
    phoneStage.style.height = Math.round(844 * scale) + 'px';
  }}

  function select(idx, pushHash) {{
    idx = Math.max(0, Math.min(SCREENS.length - 1, idx));
    current = idx;
    var s = SCREENS[idx];
    var tpl = document.getElementById('tpl-' + s.id);
    live.innerHTML = tpl.innerHTML;
    live.setAttribute('data-screen', s.id);
    live.setAttribute('aria-label', 'گلدونی — ' + s.title);
    tbTitle.textContent = fa2(s.num) + ' · ' + s.title;
    tbMeta.textContent = 'گروه ' + fa(s.group) + ' — ' + s.groupTitle;
    tbCount.textContent = fa2(s.num) + ' / ۳۰';
    prevBtn.disabled = idx === 0;
    nextBtn.disabled = idx === SCREENS.length - 1;
    sideItems.forEach(function (el) {{ el.classList.toggle('active', +el.getAttribute('data-index') === idx); }});
    var active = sideItems[idx];
    if (active && active.scrollIntoView) active.scrollIntoView({{ block: 'nearest' }});
    progress.style.width = ((idx + 1) / SCREENS.length * 100).toFixed(2) + '%';
    sideCounter.textContent = fa(idx + 1) + ' از ۳۰';
    closeSide();
    if (window.__goldoniAfterShow) {{ try {{ window.__goldoniAfterShow(live); }} catch (e) {{}} }}
  }}
  window.__goldoniGo = function (id) {{
    var idx = SCREENS.findIndex(function (s) {{ return s.id === id; }});
    if (idx >= 0) {{
      var phoneView = document.getElementById('view-phone');
      if (phoneView.hidden) setMode('phone');
      select(idx);
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}
  }};

  function setMode(mode) {{
    var phone = document.getElementById('view-phone');
    var board = document.getElementById('view-board');
    phone.hidden = mode !== 'phone';
    board.hidden = mode !== 'board';
    document.querySelectorAll('.mode-btn').forEach(function (b) {{ b.classList.toggle('active', b.getAttribute('data-mode') === mode); }});
    closeSide();
  }}
  document.querySelectorAll('.mode-btn').forEach(function (b) {{
    b.addEventListener('click', function () {{ setMode(b.getAttribute('data-mode')); }});
  }});

  prevBtn.addEventListener('click', function () {{ if (current > 0) select(current - 1); }});
  nextBtn.addEventListener('click', function () {{ if (current < SCREENS.length - 1) select(current + 1); }});
  sideItems.forEach(function (el) {{ el.addEventListener('click', function () {{ select(+el.getAttribute('data-index')); window.scrollTo({{ top: 0, behavior: 'smooth' }}); }}); }});

  document.addEventListener('keydown', function (e) {{
    if (e.key === 'ArrowLeft') {{ if (current < SCREENS.length - 1) select(current + 1); }}
    if (e.key === 'ArrowRight') {{ if (current > 0) select(current - 1); }}
    if (e.key === 'Escape') closeSide();
  }});

  document.getElementById('menu-toggle').addEventListener('click', function () {{ document.body.classList.toggle('side-open'); }});
  document.getElementById('side-close').addEventListener('click', closeSide);
  document.getElementById('side-scrim').addEventListener('click', closeSide);

  var boardBuilt = false;
  function buildBoard() {{
    if (boardBuilt) return;
    var wrap = document.getElementById('board-groups');
    GROUPS.forEach(function (g) {{
      var sec = document.createElement('section');
      sec.className = 'board-group';
      var head = document.createElement('div');
      head.className = 'board-group-title';
      head.innerHTML = '<i>' + fa(g.num) + '</i><h3>' + g.title + '</h3><span>' + g.range + '</span>';
      var row = document.createElement('div');
      row.className = 'board-row';
      SCREENS.forEach(function (s, idx) {{
        if (s.group !== g.num) return;
        var frame = document.createElement('div');
        frame.className = 'board-frame';
        frame.setAttribute('role', 'button');
        frame.setAttribute('tabindex', '0');
        frame.setAttribute('aria-label', 'باز کردن ' + s.title);
        var label = document.createElement('div');
        label.className = 'board-frame-label';
        label.innerHTML = '<span>' + s.title + '</span><b>' + fa2(s.num) + '</b>';
        var thumb = document.createElement('div');
        thumb.className = 'board-thumb';
        var screen = document.createElement('div');
        screen.className = 'screen';
        screen.innerHTML = document.getElementById('tpl-' + s.id).innerHTML;
        screen.querySelectorAll('[id]').forEach(function (el) {{ el.removeAttribute('id'); }});
        thumb.appendChild(screen);
        frame.appendChild(label);
        frame.appendChild(thumb);
        function openFrame() {{
          setMode('phone');
          select(idx);
          window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}
        frame.addEventListener('click', openFrame);
        frame.addEventListener('keydown', function (e) {{ if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); openFrame(); }} }});
        row.appendChild(frame);
      }});
      sec.appendChild(head);
      sec.appendChild(row);
      wrap.appendChild(sec);
    }});
    boardBuilt = true;
  }}

  var originalSetMode = setMode;
  setMode = function (mode) {{
    if (mode === 'board') buildBoard();
    originalSetMode(mode);
    fitPhone();
  }};
  select(0, false);
  fitPhone();
  window.addEventListener('resize', fitPhone);
  window.addEventListener('orientationchange', function () {{ setTimeout(fitPhone, 160); }});
}})();
</script>
</body>
</html>
'''


def main():
    os.makedirs(PAGES, exist_ok=True)
    # remove old page files
    for fn in os.listdir(PAGES):
        if fn.endswith(".html"):
            os.remove(os.path.join(PAGES, fn))

    css_inline = build_inline_css()
    js_inline = build_proto_js()
    data_uris = image_data_uris()
    catalog_imgs = ["plant-ficus.webp", "plant-monstera.webp", "plant-pothos.webp", "soil-cactus.webp"]
    full_asset_pages = {"21-cart", "27-order-detail"}

    frags_index = {}
    total_page_bytes = 0
    for sid, title, fn in SCREENS:
        raw = fn()
        index_frag = raw.replace("{{A}}", "assets")
        page_frag = re.sub(r"\{\{A\}\}/([a-z0-9\-]+\.webp)", lambda m: data_uris[m.group(1)], raw)
        frags_index[sid] = index_frag
        used = set(catalog_imgs) if sid in full_asset_pages else set()
        asset_map = {name: data_uris[name] for name in sorted(used) if name in data_uris}
        assets_js = ("<script>window.__GOLDONI_ASSETS = " + json.dumps(asset_map, ensure_ascii=False) + ";</script>") if asset_map else ""
        html = page_html(sid, title, page_frag, css_inline, js_inline, assets_js)
        total_page_bytes += len(html.encode("utf-8"))
        with open(os.path.join(PAGES, sid + ".html"), "w", encoding="utf-8") as f:
            f.write(html)

    index_js = re.sub(r"\s*/\*STANDALONE_NAV_START\*/.*?/\*STANDALONE_NAV_END\*/", "", js_inline, flags=re.S)
    index_html = build_index(frags_index)
    index_assets = json.dumps({name: "assets/" + name for name in sorted(data_uris)}, ensure_ascii=False)
    index_html = (index_html.replace("@@CSS_INLINE@@", css_inline)
                  .replace("@@PROTO_JS@@", index_js)
                  .replace("@@ASSETS_JSON@@", index_assets))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)

    print("Built", len(SCREENS), "self-contained pages and index.html")
    print("index bytes:", len(index_html.encode("utf-8")))
    print("pages total bytes:", total_page_bytes)


if __name__ == "__main__":
    main()
