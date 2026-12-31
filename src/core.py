# -*- coding: utf-8 -*-
"""Core helpers, icon sprite and shared snippets for the Goldoni UI prototype."""

FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n):
    return str(n).translate(FA_DIGITS)


def price_num(price):
    s = str(price).translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")).replace("٬", "").replace(",", "")
    digits = "".join(ch for ch in s if ch.isdigit())
    return int(digits) if digits else 0


WISH_IDS = {
    "فیکوس الاستیکا": "ficus",
    "فیکوس لیراتا": "ficus-lyrata",
    "برگ انجیری مونسترا": "monstera",
    "پتوس نئون": "pothos",
    "سانسوریا شمشیری": "sansevieria",
    "زاموفیلیا مشکی": "zamiifolia",
    "خاک کاکتوس و ساکولنت": "soil",
    "گلدان سفالی دست‌ساز": "pot",
    "ست گلدان سرامیکی": "ceramic",
}


def asset(name):
    return "{{A}}/" + name


def icon(name, cls="", size=None):
    st = f' style="width:{size}px;height:{size}px"' if size else ""
    return f'<svg class="icon {cls}" aria-hidden="true"{st}><use href="#i-{name}"></use></svg>'


def img(name, alt, cls="", extra=""):
    return f'<img class="{cls}" src="{asset(name)}" alt="{alt}"{(" " + extra) if extra else ""}>'


def go(screen_id):
    return f'href="{screen_id}.html" data-goto="{screen_id}"'


def link(screen_id, inner, cls="", extra=""):
    return f'<a class="{cls}" {go(screen_id)} {extra}>{inner}</a>'


def toast_attr(text):
    return f'data-toast="{text}"'


SPRITE = """
<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0;overflow:hidden" aria-hidden="true">
  <symbol id="i-brand" viewBox="0 0 24 24"><path d="M12 21c0-6.7 3.4-12 9-15.2.2 6.8-2.9 12-9 15.2Z"/><path d="M12 21C8.5 17 5.2 14.4 3 13.4 3.3 9 6.1 6.3 10 6c.3 2.2.9 4.2 2 6"/><path d="M6.5 21h11"/></symbol>
  <symbol id="i-home" viewBox="0 0 24 24"><path d="M3 10.8 12 3.5l9 7.3V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1Z"/></symbol>
  <symbol id="i-grid" viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/></symbol>
  <symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></symbol>
  <symbol id="i-bag" viewBox="0 0 24 24"><path d="M5.5 8h13l1 12.2a.8.8 0 0 1-.8.8H5.3a.8.8 0 0 1-.8-.8Z"/><path d="M9 8V6.2a3 3 0 0 1 6 0V8"/></symbol>
  <symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4.5 20.5c.8-3.8 3.6-6 7.5-6s6.7 2.2 7.5 6"/></symbol>
  <symbol id="i-arrow-right" viewBox="0 0 24 24"><path d="M4 12h16"/><path d="m14 6 6 6-6 6"/></symbol>
  <symbol id="i-arrow-left" viewBox="0 0 24 24"><path d="M20 12H4"/><path d="m10 6-6 6 6 6"/></symbol>
  <symbol id="i-chevron-left" viewBox="0 0 24 24"><path d="m14.5 6-6 6 6 6"/></symbol>
  <symbol id="i-chevron-right" viewBox="0 0 24 24"><path d="m9.5 6 6 6-6 6"/></symbol>
  <symbol id="i-chevron-down" viewBox="0 0 24 24"><path d="m6 9.5 6 6 6-6"/></symbol>
  <symbol id="i-chevron-up" viewBox="0 0 24 24"><path d="m6 14.5 6-6 6 6"/></symbol>
  <symbol id="i-heart" viewBox="0 0 24 24"><path d="M20.8 5.8a5.4 5.4 0 0 0-7.6 0L12 7l-1.2-1.2a5.4 5.4 0 0 0-7.6 7.6L12 22l8.8-8.6a5.4 5.4 0 0 0 0-7.6Z"/></symbol>
  <symbol id="i-star" viewBox="0 0 24 24"><path d="m12 3 2.8 5.8 6.3.9-4.6 4.5 1.1 6.3L12 17.6l-5.6 2.9 1.1-6.3-4.6-4.5 6.3-.9Z"/></symbol>
  <symbol id="i-sliders" viewBox="0 0 24 24"><path d="M4 7h10M18 7h2M4 17h2M10 17h10M4 12h4M12 12h8"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/><circle cx="10" cy="12" r="2"/></symbol>
  <symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 1.8"/></symbol>
  <symbol id="i-truck" viewBox="0 0 24 24"><path d="M3 6h11v10H3zM14 9h4l3 3v4h-7z"/><circle cx="7" cy="18" r="1.8"/><circle cx="17.5" cy="18" r="1.8"/></symbol>
  <symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 21s8-3.5 8-10V5.5L12 3 4 5.5V11c0 6.5 8 10 8 10Z"/><path d="m8.5 11.5 2.4 2.4 4.6-5"/></symbol>
  <symbol id="i-check" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></symbol>
  <symbol id="i-check-circle" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="m8 12.2 2.7 2.7 5.4-5.8"/></symbol>
  <symbol id="i-eye" viewBox="0 0 24 24"><path d="M2.5 12S5.5 5.8 12 5.8 21.5 12 21.5 12 18.5 18.2 12 18.2 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="3"/></symbol>
  <symbol id="i-eye-off" viewBox="0 0 24 24"><path d="M3 3l18 18"/><path d="M10.6 6.1c.5-.1.9-.1 1.4-.1 6.5 0 9.5 6 9.5 6a17 17 0 0 1-2.7 3.5M6.2 6.9C3.8 8.5 2.5 12 2.5 12s3 6 9.5 6c1.4 0 2.7-.3 3.9-.7"/><path d="M10 10a3 3 0 0 0 4 4"/></symbol>
  <symbol id="i-phone" viewBox="0 0 24 24"><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18h3"/></symbol>
  <symbol id="i-mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></symbol>
  <symbol id="i-lock" viewBox="0 0 24 24"><rect x="4.5" y="10" width="15" height="11" rx="2.5"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/><path d="M12 14v3"/></symbol>
  <symbol id="i-key" viewBox="0 0 24 24"><circle cx="8" cy="15" r="4"/><path d="m11 12 8-8M16.5 6.5l3 3M14 9l2 2"/></symbol>
  <symbol id="i-map-pin" viewBox="0 0 24 24"><path d="M12 21s7-6.1 7-11.2A7 7 0 0 0 5 9.8C5 14.9 12 21 12 21Z"/><circle cx="12" cy="9.8" r="2.4"/></symbol>
  <symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
  <symbol id="i-minus" viewBox="0 0 24 24"><path d="M5 12h14"/></symbol>
  <symbol id="i-trash" viewBox="0 0 24 24"><path d="M4 7h16M9 7V4.5h6V7M6.5 7l.8 13h9.4l.8-13M10 11v5M14 11v5"/></symbol>
  <symbol id="i-edit" viewBox="0 0 24 24"><path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16Z"/><path d="m13.5 6.5 4 4"/></symbol>
  <symbol id="i-bell" viewBox="0 0 24 24"><path d="M6 17V11a6 6 0 0 1 12 0v6l1.5 2h-15Z"/><path d="M10 21h4"/></symbol>
  <symbol id="i-headset" viewBox="0 0 24 24"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="7" rx="1.5"/><rect x="17" y="13" width="4" height="7" rx="1.5"/><path d="M20 19c0 2-2 2.5-5 2.5"/></symbol>
  <symbol id="i-settings" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.9l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.9-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.9.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.9 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.9.3h.1a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.9-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.9v.1a1.7 1.7 0 0 0 1.5 1h.2a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.6 1Z"/></symbol>
  <symbol id="i-logout" viewBox="0 0 24 24"><path d="M9.5 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4.5"/><path d="m16 17 5-5-5-5"/><path d="M21 12H9"/></symbol>
  <symbol id="i-package" viewBox="0 0 24 24"><path d="m12 3 8.5 4.5v9L12 21l-8.5-4.5v-9Z"/><path d="m3.5 7.5 8.5 4.5 8.5-4.5M12 12v9M7.8 5.2l8.4 4.5"/></symbol>
  <symbol id="i-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></symbol>
  <symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M18.7 5.3l-1.4 1.4M6.7 17.3l-1.4 1.4"/></symbol>
  <symbol id="i-droplet" viewBox="0 0 24 24"><path d="M12 3s6.5 6.7 6.5 11.2a6.5 6.5 0 0 1-13 0C5.5 9.7 12 3 12 3Z"/><path d="M9.2 14.5a2.9 2.9 0 0 0 2.8 2.8"/></symbol>
  <symbol id="i-wind" viewBox="0 0 24 24"><path d="M3 8h10a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h7a2.5 2.5 0 1 1-2.5 2.5"/></symbol>
  <symbol id="i-leaf" viewBox="0 0 24 24"><path d="M20 4C11 4 4.5 8 4.5 15c0 2.3 1.2 4 3 5C11.5 20 20 14 20 4Z"/><path d="M4.5 20c3.3-5 7.2-8.2 11.5-10.5"/></symbol>
  <symbol id="i-sprout" viewBox="0 0 24 24"><path d="M12 21v-8"/><path d="M12 13C9.5 9.4 6.4 8.7 3.5 9.2 4 12.8 7.2 15 12 13ZM12 11c.6-3.2 2.7-5.4 6-6.5 1.2 3.5-.6 6.2-6 6.5Z"/></symbol>
  <symbol id="i-flower" viewBox="0 0 24 24"><circle cx="12" cy="12" r="2.5"/><path d="M12 9.5C10 7.2 10.4 4.4 12 3c1.6 1.4 2 4.2 0 6.5ZM14.5 12c2.3-2 5.1-1.6 6.5 0-1.4 1.6-4.2 2-6.5 0ZM12 14.5c2 2.3 1.6 5.1 0 6.5-1.6-1.4-2-4.2 0-6.5ZM9.5 12C7.2 14 4.4 13.6 3 12c1.4-1.6 4.2-2 6.5 0Z"/></symbol>
  <symbol id="i-tag" viewBox="0 0 24 24"><path d="M20 13 13 20l-9-9V4h7Z"/><circle cx="8" cy="8" r="1.3"/></symbol>
  <symbol id="i-card" viewBox="0 0 24 24"><rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M3 10h18M7 15h4"/></symbol>
  <symbol id="i-wallet" viewBox="0 0 24 24"><path d="M4 7.5A2.5 2.5 0 0 1 6.5 5H18v3"/><rect x="4" y="7.5" width="16.5" height="12" rx="2.5"/><path d="M20.5 12h-4a2 2 0 0 0 0 4h4Z"/></symbol>
  <symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.5h.01"/></symbol>
  <symbol id="i-message" viewBox="0 0 24 24"><path d="M20.5 11.5a8.5 8.5 0 0 1-12.7 7.4L3.5 20l1.3-4.1A8.5 8.5 0 1 1 20.5 11.5Z"/></symbol>
  <symbol id="i-camera" viewBox="0 0 24 24"><path d="M4 8h3l1.5-2h7L17 8h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1Z"/><circle cx="12" cy="13.5" r="3.2"/></symbol>
  <symbol id="i-copy" viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></symbol>
  <symbol id="i-share" viewBox="0 0 24 24"><circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="m8.2 10.8 7.6-4.4M8.2 13.2l7.6 4.4"/></symbol>
  <symbol id="i-sort" viewBox="0 0 24 24"><path d="M8 4v16M4.5 7.5 8 4l3.5 3.5M16 20V4M12.5 16.5 16 20l3.5-3.5"/></symbol>
  <symbol id="i-refresh" viewBox="0 0 24 24"><path d="M20 11a8 8 0 0 0-14.8-3.5L4 9M4 4v5h5M4 13a8 8 0 0 0 14.8 3.5L20 15M20 20v-5h-5"/></symbol>
  <symbol id="i-gift" viewBox="0 0 24 24"><rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8.5h14V12M12 8v12.5M12 8c-1.5-4-6-4-6-1.5S9.5 8 12 8ZM12 8c1.5-4 6-4 6-1.5S14.5 8 12 8Z"/></symbol>
  <symbol id="i-pet" viewBox="0 0 24 24"><circle cx="12" cy="15" r="4"/><circle cx="6" cy="11" r="2"/><circle cx="18" cy="11" r="2"/><circle cx="9" cy="6.5" r="2"/><circle cx="15" cy="6.5" r="2"/></symbol>
  <symbol id="i-thermometer" viewBox="0 0 24 24"><path d="M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0Z"/><path d="M12 10v7"/></symbol>
</svg>
"""


def statusbar():
    return """
    <div class="statusbar">
      <span class="status-time">۹:۴۱</span>
      <span class="status-icons" aria-hidden="true">
        <svg width="17" height="12" viewBox="0 0 17 12" fill="currentColor"><rect x="0" y="8" width="3" height="4" rx=".7"/><rect x="4.5" y="6" width="3" height="6" rx=".7"/><rect x="9" y="3.5" width="3" height="8.5" rx=".7"/><rect x="13.5" y="1" width="3" height="11" rx=".7"/></svg>
        <svg width="16" height="12" viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M1.2 4.3a10 10 0 0 1 13.6 0M3.7 6.8a6.3 6.3 0 0 1 8.6 0M6.2 9.2a2.7 2.7 0 0 1 3.6 0"/><circle cx="8" cy="11" r=".8" fill="currentColor" stroke="none"/></svg>
        <svg width="25" height="12" viewBox="0 0 25 12" fill="none"><rect x=".7" y=".7" width="20" height="10.6" rx="3" stroke="currentColor" stroke-width="1.2"/><rect x="2.3" y="2.3" width="16" height="7.4" rx="1.6" fill="currentColor"/><path d="M22.4 4.2c.8.3 1.3 1 1.3 1.8s-.5 1.5-1.3 1.8Z" fill="currentColor"/></svg>
      </span>
    </div>"""


def home_bar(light=False):
    return f'<div class="home-bar{" light" if light else ""}"></div>'


def brand(light=False, sub=False, name="گُلدونی", href="12-home-logged-in", extra_cls=""):
    sub_html = '<span class="brand-sub">گیاه، برای زندگی شهری</span>' if sub else ""
    return f'''<a class="brand {('brand-light' if light else '')} {extra_cls}" {go(href)}>
      <span class="brand-mark">{icon("brand")}</span>
      <span><span class="brand-name">{name}<span class="dot">.</span></span>{sub_html}</span>
    </a>'''


def nav_item(screen_id, icon_name, label, active=False, badge=None, locked=False):
    cls = "nav-item active" if active else "nav-item"
    badge_html = f'<span class="nav-badge">{badge}</span>' if badge else ""
    lock_html = f'<span class="lock-dot">{icon("lock")}</span>' if locked else ""
    return f'<a class="{cls}" {go(screen_id)}>{icon(icon_name)}{lock_html}{badge_html}<span>{label}</span></a>'


def bottom_nav(active="home", cart_count="۲"):
    items = {
        "home": ("12-home-logged-in", "home", "خانه"),
        "cats": ("13-categories", "grid", "دسته‌بندی"),
        "search": ("15-search", "search", "جست‌وجو"),
        "cart": ("21-cart", "bag", "سبد خرید"),
        "profile": ("25-profile", "user", "حساب من"),
    }
    html = ['<nav class="bottom-nav" aria-label="ناوبری اصلی">']
    for key, (sid, ic, label) in items.items():
        html.append(nav_item(sid, ic, label, active=(key == active), badge=(cart_count if key == "cart" else None)))
    html.append("</nav>")
    return "".join(html)


def appbar(title, back=None, right="", subtitle=None, center=False, extra_cls=""):
    back_html = link(back, icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت"') if back else '<span class="appbar-spacer"></span>'
    sub_html = f'<span class="appbar-sub">{subtitle}</span>' if subtitle else ""
    return f'''<header class="appbar {('appbar-center' if center else '')} {extra_cls}">
      {back_html}
      <h1>{title}{sub_html}</h1>
      {right if right else ''}
    </header>'''


def product_card(name, img_name, price, old=None, cat="گیاه آپارتمانی", sub=None, badge=None, badge_cls="badge-terra",
                 rating=None, count=None, heart="", heart_active=False, heart_locked=False, target="19-product-detail",
                 alt=None, extra_attr="", wish_id=None):
    alt = alt or name
    wid = wish_id if wish_id is not None else WISH_IDS.get(name, "")
    badge_html = f'<span class="badge {badge_cls}">{badge}</span>' if badge else ""
    old_html = f'<span class="old-price">{old}</span>' if old else ""
    count_html = '<span class="count">(' + str(count) + ')</span>' if count else ''
    rating_html = f'<span class="rating-line">{icon("star")}<span>{rating}</span>{count_html}</span>' if rating else ""
    sub_html = f'<span class="product-sub">{sub}</span>' if sub else ""
    if heart_locked:
        heart_html = f'<button type="button" class="heart-btn locked" data-goto="05-login" aria-label="ورود برای افزودن به علاقه‌مندی‌ها">{icon("lock")}</button>'
    else:
        hcls = "heart-btn active" if heart_active else "heart-btn"
        heart_html = f'<button type="button" class="{hcls}" data-wish-id="{wid}" aria-pressed="{"true" if heart_active else "false"}" aria-label="افزودن به علاقه‌مندی‌ها">{icon("heart", "filled" if heart_active else "")}</button>'
    return f'''<article class="product-card" data-product-id="{wid}" data-price="{price_num(price)}" data-img="{img_name}" data-name="{name}" {extra_attr}>
      <a class="product-link" {go(target)}>
        <div class="product-media">
          {img(img_name, alt)}
          {badge_html}
        </div>
        <div class="product-meta">
          <span class="product-cat">{cat}</span>
          <h4 class="product-name">{name}</h4>
          {sub_html}
          <div class="price-row"><span class="price">{price} <small>تومان</small></span>{old_html}</div>
          {rating_html}
        </div>
      </a>
      {heart_html}
    </article>'''


def mini_product(name, img_name, price, target="19-product-detail", badge=None, alt=None):
    badge_html = f'<span class="badge {badge[1]}" style="position:absolute;top:8px;right:8px">{badge[0]}</span>' if badge else ""
    return f'''<a class="mini-product" {go(target)}>
      <div style="position:relative">{img(img_name, alt or name)}{badge_html}</div>
      <div class="mini-body"><span class="mini-name">{name}</span><span class="price">{price} <small style="font-size:9px;color:var(--muted);font-weight:400">تومان</small></span></div>
    </a>'''
