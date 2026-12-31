# -*- coding: utf-8 -*-
"""Screens 25–30: profile, orders, wishlist, addresses and logout confirmation."""
from core import *
from screens_a import _screen


# ---------------------------------------------------------------------------
# 25 — پروفایل کاربری
# ---------------------------------------------------------------------------
def s25_profile():
    inner = f'''
    <div class="scroll" style="padding-top:2px;padding-bottom:16px">
      <div class="home-head" style="padding-bottom:10px">
        <div class="home-greet"><span style="display:block;font-size:10px;color:var(--muted);margin-bottom:2px">حساب من</span><strong style="font-size:20px">سلام، مونا</strong></div>
        <div class="home-head-actions">
          <button type="button" class="icon-btn" data-toast="اعلان تازه‌ای نداری" aria-label="اعلان‌ها" style="position:relative">{icon("bell")}<span class="dot"></span></button>
        </div>
      </div>
      <div class="profile-hero">
        <div class="profile-hero-top">
          <div class="profile-avatar">مر</div>
          <div style="min-width:0">
            <h1>مونا جعفری</h1>
            <p>۰۹۱۲ ۳۴۵ ۶۷۸۹</p>
          </div>
          <button type="button" class="profile-edit" data-toast="ویرایش اطلاعات حساب" aria-label="ویرایش حساب">{icon("edit")}</button>
        </div>
        <div class="profile-stats">
          <div class="profile-stat"><strong>۳</strong><span>سفارش</span></div>
          <div class="profile-stat"><strong data-bind="wish-stat">۲</strong><span>علاقه‌مندی</span></div>
          <div class="profile-stat"><strong>۲</strong><span>آدرس</span></div>
        </div>
      </div>
      <div class="menu-card">
        <a class="menu-row" {go("26-orders")}>
          <span class="menu-ic">{icon("package")}</span><span>سفارش‌های من</span>
          <span class="menu-hint"><span class="badge badge-soft">۱ در راه</span>{icon("chevron-left", "sm")}</span>
        </a>
        <a class="menu-row" {go("28-wishlist")}>
          <span class="menu-ic">{icon("heart")}</span><span>علاقه‌مندی‌ها</span>
          <span class="menu-hint"><span data-bind="wish-count-hint">۲ مورد</span> {icon("chevron-left", "sm")}</span>
        </a>
        <a class="menu-row" {go("29-addresses")}>
          <span class="menu-ic">{icon("map-pin")}</span><span>آدرس‌های من</span>
          <span class="menu-hint">۲ آدرس {icon("chevron-left", "sm")}</span>
        </a>
        <a class="menu-row" {go("20-product-reviews")}>
          <span class="menu-ic">{icon("message")}</span><span>نظرات من</span>
          <span class="menu-hint">{icon("chevron-left", "sm")}</span>
        </a>
        <button type="button" class="menu-row" style="width:100%;border:none;border-bottom:1px solid var(--line-2);background:transparent;padding:0;text-align:right;cursor:pointer" data-toast="پشتیبانی گُلدونی، هر روز ۹ تا ۲۱ پاسخگوست">
          <span class="menu-ic">{icon("headset")}</span><span>پشتیبانی و سوالات پرتکرار</span>
          <span class="menu-hint">{icon("chevron-left", "sm")}</span>
        </button>
        <button type="button" class="menu-row" style="width:100%;border:none;background:transparent;padding:0;text-align:right;cursor:pointer" data-toast="تنظیمات حساب و اعلان‌ها">
          <span class="menu-ic">{icon("settings")}</span><span>تنظیمات و اعلان‌ها</span>
          <span class="menu-hint">{icon("chevron-left", "sm")}</span>
        </button>
      </div>
      <button type="button" class="btn btn-danger-soft logout-btn-wrap" {go("30-logout-confirm")}>{icon("logout", "sm")} خروج از حساب</button>
      <div class="center-text" style="margin-top:13px;font-size:9.5px;color:#A6AEA8">گُلدونی · نسخه ۱٫۰</div>
    </div>
    {bottom_nav("profile")}'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 26 — سفارش‌های من
# ---------------------------------------------------------------------------
def _order_card(code, date, status, status_cls, products, total, foot, target="27-order-detail", order_status="current"):
    thumbs = "".join(f'<span class="order-product-thumb">{img(p, name)}</span>' for p, name in products[:2])
    if len(products) > 2:
        thumbs += f'<span class="more-count">+{fa(len(products) - 2)}</span>'
    return f'''<article class="order-card" data-order-status="{order_status}">
      <div class="order-top">
        <div><strong>{code}</strong><small>{date}</small></div>
        <span class="badge {status_cls}">{status}</span>
      </div>
      <div class="order-products">
        {thumbs}
        <div class="order-total"><small>مجموع سفارش</small><strong>{total} <small style="font-weight:400;color:var(--muted)">تومان</small></strong></div>
      </div>
      <div class="order-bottom">
        <span class="order-status-line"><span class="dot"></span><span data-order-foot>{foot}</span></span>
        <a class="link-detail" {go(target)}>جزئیات سفارش {icon("arrow-left", "sm")}</a>
      </div>
    </article>'''


def s26_orders():
    cards = ""
    cards += _order_card("GD-۱۴۰۵-۲۸۴۱", "امروز، ۱۰ دی ۱۴۰۵ · ساعت ۱۲:۴۰", "در حال آماده‌سازی", "badge-soft",
                         [("plant-ficus.webp", "فیکوس الاستیکا"), ("soil-cactus.webp", "خاک کاکتوس")], "۷۵۳٬۷۰۰", "تحویل امروز، ۱۶ تا ۲۰", order_status="current")
    cards += _order_card("GD-۱۴۰۵-۲۷۹۶", "۲۸ آذر ۱۴۰۵ · ساعت ۱۰:۱۵", "تحویل شده", "badge-green",
                         [("plant-monstera.webp", "برگ انجیری مونسترا"), ("pot-ceramic.webp", "ست گلدان سرامیکی")], "۱٬۲۱۰٬۰۰۰", "تحویل در ۲۸ آذر، ۱۸:۲۲", order_status="done")
    cards += _order_card("GD-۱۴۰۵-۲۶۱۰", "۱۴ آذر ۱۴۰۵ · ساعت ۱۹:۰۲", "لغو شده", "badge-danger",
                         [("plant-pothos.webp", "پتوس نئون")], "۱۸۵٬۰۰۰", "بازگشت مبلغ به حساب، ۱۵ آذر", order_status="canceled")
    inner = f'''
    {appbar("سفارش‌های من", back="25-profile")}
    <div class="scroll" style="padding-top:2px">
      <div class="orders-tabs">
        <button type="button" class="chip active" data-order-filter="all">همه (۳)</button>
        <button type="button" class="chip" data-order-filter="current">جاری (۱)</button>
        <button type="button" class="chip" data-order-filter="done">تحویل‌شده (۱)</button>
        <button type="button" class="chip" data-order-filter="canceled">لغوشده (۱)</button>
      </div>
      {cards}
      <div class="auth-trust" style="margin-top:6px">{icon("info")} فقط سفارش‌های ۶ ماه اخیر نمایش داده می‌شود</div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 27 — جزئیات و پیگیری سفارش
# ---------------------------------------------------------------------------
def s27_order_detail():
    inner = f'''
    {appbar("جزئیات سفارش", back="26-orders", right=f'<button type="button" class="icon-btn plain" data-copy="GD-۱۴۰۵-۲۸۴۱" aria-label="کپی کد سفارش">{icon("copy")}</button>')}
    <div class="scroll" style="padding-top:2px">
      <div class="row between" style="margin-bottom:11px;padding:0 2px">
        <div><small class="muted" style="font-size:10px">کد سفارش</small><strong data-bind="order-code" style="display:block;font-size:15px;direction:ltr;text-align:right">GD-۱۴۰۵-۲۸۴۱</strong></div>
        <span class="badge badge-soft" style="min-height:26px;padding:0 10px">در حال آماده‌سازی</span>
      </div>
      <div class="order-stepper">
        <div class="o-step done"><span class="o-dot">{icon("check")}</span><span>ثبت سفارش</span></div>
        <div class="o-step on"><span class="o-dot">{icon("package")}</span><span>آماده‌سازی</span></div>
        <div class="o-step"><span class="o-dot">{icon("truck")}</span><span>ارسال</span></div>
        <div class="o-step"><span class="o-dot">{icon("home")}</span><span>تحویل</span></div>
      </div>
      <div class="info-card">
        <h3>زمان و نحوهٔ تحویل</h3>
        <div class="info-row">{icon("clock")}<div><span>بازهٔ تحویل:</span> <strong data-bind="order-time">امروز، ۱۰ دی · ۱۶ تا ۲۰</strong></div></div>
        <div class="info-row">{icon("truck")}<div><span>ارسال با:</span> <strong>پیک اختصاصی گُلدونی</strong></div></div>
        <div class="info-row">{icon("map-pin")}<div><span>آدرس:</span> <strong data-bind="order-address">بیرجند، خیابان معلم، کوچهٔ ۱۲، پلاک ۸، واحد ۲</strong></div></div>
      </div>
      <div class="info-card">
        <h3>کالاهای سفارش (<span data-bind="order-items-count">۲</span>)</h3>
        <div data-order-items>
        <div class="order-line-item">
          <span class="cart-thumb">{img("plant-ficus.webp", "فیکوس الاستیکا")}</span>
          <div class="info"><strong>فیکوس الاستیکا</strong><small>گلدان سفالی · سایز ۱۶ سانتی‌متر × ۱</small></div>
          <span class="line-price">۶۸۵٬۰۰۰</span>
        </div>
        <div class="order-line-item">
          <span class="cart-thumb">{img("soil-cactus.webp", "خاک کاکتوس")}</span>
          <div class="info"><strong>خاک کاکتوس و ساکولنت</strong><small>کیسهٔ ۲ کیلوگرمی × ۱</small></div>
          <span class="line-price">۹۸٬۰۰۰</span>
        </div>
        </div>
      </div>
      <div class="summary" style="margin-top:0" data-order-summary>
        <div class="summary-row"><span>جمع کالاها</span><strong>۷۸۳٬۰۰۰ تومان</strong></div>
        <div class="summary-row discount"><span>تخفیف کد GOL10</span><strong>−۷۸٬۳۰۰ تومان</strong></div>
        <div class="summary-row"><span>هزینه ارسال</span><strong>۴۹٬۰۰۰ تومان</strong></div>
        <div class="summary-row summary-total"><span>مبلغ پرداختی</span><strong>۷۵۳٬۷۰۰ تومان</strong></div>
      </div>
      <div class="btn-row" style="margin-top:14px">
        <button type="button" class="btn btn-secondary btn-sm" data-toast="پشتیبانی گُلدونی: ۰۵۱ ۳۲ ۰۰ ۰۰ ۰۰">{icon("headset", "sm")} پشتیبانی</button>
        <button type="button" class="btn btn-danger-soft btn-sm" data-cancel-order>لغو سفارش</button>
      </div>
      <div class="auth-trust" style="margin-top:13px">{icon("shield")} پرداخت اینترنتی · ۱۲:۴۱ امروز</div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 28 — علاقه‌مندی‌ها
# ---------------------------------------------------------------------------
def s28_wishlist():
    inner = f'''
    {appbar("علاقه‌مندی‌ها", back="25-profile", right='<button type="button" class="btn-text" data-add-all-wish>افزودن همه</button>')}
    <div class="scroll" style="padding-top:2px">
      <div class="wishlist-note">{icon("heart", "filled")} <span data-bind="wish-note">۲ گیاه رو برای خرید بعدی ذخیره کرده‌ای</span></div>
      <div class="product-grid wishlist-grid">
        {product_card("برگ انجیری مونسترا", "plant-monstera.webp", "۸۹۰٬۰۰۰", cat="گیاه آپارتمانی", badge="پرفروش", badge_cls="badge-green", rating="۴٫۹", count="۸۶", heart_active=True)}
        {product_card("پتوس نئون", "plant-pothos.webp", "۱۸۵٬۰۰۰", old="۲۲۰٬۰۰۰", cat="گیاه رونده", badge="٪۱۶", rating="۴٫۷", count="۹۳", heart_active=True)}
      </div>
      <div class="section-head">
        <h2>شاید این‌ها رو هم دوست داشته باشی</h2>
        <span class="more">پیشنهاد گُلدونی</span>
      </div>
      <div class="h-scroll">
        {mini_product("سانسوریا شمشیری", "plant-sansevieria.webp", "۳۱۰٬۰۰۰")}
        {mini_product("گلدان سفالی دست‌ساز", "pot-terracotta.webp", "۱۴۵٬۰۰۰")}
        {mini_product("ست گلدان سرامیکی", "pot-ceramic.webp", "۳۲۰٬۰۰۰", badge=("جدید", "badge-green"))}
      </div>
      <div class="alert alert-soft" style="margin-top:14px">
        {icon("info", "sm")}
        <div>با ضربه زدن روی قلب کنار هر گیاه، می‌تونی از لیست علاقه‌مندی‌ها حذفش کنی.</div>
      </div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 29 — مدیریت آدرس‌ها
# ---------------------------------------------------------------------------
def s29_addresses():
    inner = f'''
    {appbar("آدرس‌های من", back="25-profile", right=f'<button type="button" class="icon-btn plain" data-scroll-to=".addr-form" aria-label="افزودن آدرس">{icon("plus")}</button>')}
    <div class="scroll" style="padding-top:2px">
      <div class="addr-card">
        <span class="pin-box">{icon("map-pin")}</span>
        <div class="addr-main">
          <div class="addr-line"><strong>خانه</strong><span class="badge badge-soft" style="font-size:9px;min-height:20px">پیش‌فرض</span></div>
          <p>مونا جعفری · ۰۹۱۲ ۳۴۵ ۶۷۸۹<br>بیرجند، خیابان معلم، کوچهٔ ۱۲، پلاک ۸، واحد ۲</p>
        </div>
        <div class="addr-actions">
          <button type="button" data-toast="ویرایش آدرس خانه" aria-label="ویرایش آدرس">{icon("edit")}</button>
        </div>
      </div>
      <div class="addr-card">
        <span class="pin-box" style="background:var(--terra-soft);color:var(--terra)">{icon("map-pin")}</span>
        <div class="addr-main">
          <div class="addr-line"><strong>محل کار</strong></div>
          <p>مونا جعفری · ۰۹۱۲ ۳۴۵ ۶۷۸۹<br>بیرجند، بلوار امام رضا، ساختمان آفتاب، طبقهٔ ۲، واحد ۵</p>
        </div>
        <div class="addr-actions">
          <button type="button" data-toast="ویرایش آدرس محل کار" aria-label="ویرایش آدرس">{icon("edit")}</button>
          <button type="button" class="del" data-addr-delete aria-label="حذف آدرس">{icon("trash")}</button>
        </div>
      </div>
      <div class="addr-form">
        <h2>{icon("plus")} افزودن آدرس جدید</h2>
        <div class="form-stack">
          <div class="addr-type">
            <span class="chip active">خانه</span>
            <span class="chip">محل کار</span>
            <span class="chip">سایر</span>
          </div>
          <div class="field">
            <label class="field-label" for="addr-name">نام گیرنده</label>
            <div class="input-wrap">{icon("user", "sm")}<input class="input" id="addr-name" type="text" placeholder="مثلاً مونا جعفری" value="مونا جعفری"></div>
          </div>
          <div class="field">
            <label class="field-label" for="addr-phone">شماره تماس</label>
            <div class="input-wrap">{icon("phone", "sm")}<input class="input" id="addr-phone" type="tel" placeholder="۰۹۱۲ ۰۰۰ ۰۰۰۰" value="۰۹۱۲ ۳۴۵ ۶۷۸۹"></div>
          </div>
          <div class="field">
            <label class="field-label" for="addr-text">نشانی کامل</label>
            <div class="input-wrap" style="align-items:flex-start;padding:0 12px"><textarea class="input" id="addr-text" placeholder="خیابان، کوچه، پلاک، واحد"></textarea></div>
          </div>
          <label class="check-row" style="margin-top:1px"><input type="checkbox" id="addr-default"><span>این آدرس پیش‌فرض من باشد</span></label>
          <button type="button" class="btn btn-primary" data-addr-save>{icon("check", "sm")} ذخیره آدرس</button>
        </div>
      </div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 30 — تأیید خروج از حساب
# ---------------------------------------------------------------------------
def s30_logout_confirm():
    inner = f'''
    <div class="modal-bg" aria-hidden="true">
      <div style="height:44px"></div>
      <div class="bg-inner">
        <div style="height:22px"></div>
        <div class="bg-profile"></div>
        <div class="bg-line"></div>
        <div class="bg-line short"></div>
        <div class="bg-line"></div>
        <div class="bg-line short"></div>
        <div class="bg-line"></div>
      </div>
    </div>
    <div class="modal-scrim"></div>
    <div class="logout-sheet" role="dialog" aria-modal="true" aria-labelledby="logout-title">
      <div class="sheet-grip"></div>
      <div class="logout-icon">{icon("logout")}</div>
      <h2 id="logout-title">از حسابت خارج می‌شوی؟</h2>
      <p>با خروج از حساب، سبد خرید و اطلاعات علاقه‌مندی‌هات از این دستگاه پاک می‌شه و برای دیدنشون دوباره باید وارد بشی.</p>
      {link("04-pre-login-home", "خروج از حساب", "btn btn-danger", "data-logout")}
      {link("25-profile", "انصراف", "btn btn-secondary")}
    </div>'''
    return _screen(inner)
