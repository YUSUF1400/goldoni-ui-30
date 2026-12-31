# -*- coding: utf-8 -*-
"""Screens 19–24: product detail, reviews, cart, checkout and success."""
from core import *
from screens_a import _screen


# ---------------------------------------------------------------------------
# 19 — جزئیات محصول
# ---------------------------------------------------------------------------
def s19_product_detail():
    inner = f'''
    <div class="scroll" style="padding:2px 0 12px">
      <div class="pd-gallery">
        {img("plant-ficus.webp", "فیکوس الاستیکا در گلدان سفالی دست‌ساز", "", "data-pd-main")}
        <div class="pd-top">
          {link("14-category-list", icon("arrow-right"), "icon-btn", 'aria-label="بازگشت به لیست محصولات"')}
          <div class="pd-actions">
            <button type="button" class="icon-btn heart-toggle" data-wish-id="ficus" aria-label="افزودن به علاقه‌مندی‌ها">{icon("heart")}</button>
            <button type="button" class="icon-btn" data-toast="لینک محصول کپی شد" aria-label="اشتراک‌گذاری">{icon("share")}</button>
          </div>
        </div>
        <div class="pd-dots" data-pd-dots><i class="on"></i><i></i><i></i></div>
      </div>
      <div class="pd-thumbs">
        <button type="button" class="pd-thumb on" data-toast="تصویر ۱ از ۳">{img("plant-ficus.webp", "نمای اصلی فیکوس")}</button>
        <button type="button" class="pd-thumb" data-toast="گلدان سفالی دست‌ساز">{img("pot-terracotta.webp", "گلدان سفالی")}</button>
        <button type="button" class="pd-thumb" data-toast="خاک مناسب گیاه">{img("soil-cactus.webp", "خاک گلدان")}</button>
      </div>
      <div style="padding:0 16px">
        <div class="pd-title-row">
          <div>
            <h1>فیکوس الاستیکا</h1>
            <div class="pd-sub">
              {link("20-product-reviews", icon("star") + '<span>۴٫۸</span><span class="count">(۱۲۴ نظر)</span>', "rating-line")}
              <span class="dot"></span>
              <span style="color:var(--green);font-weight:600">موجود در انبار</span>
            </div>
          </div>
          <div class="pd-price">
            <strong><span data-pd-price>۶۸۵٬۰۰۰</span> <small>تومان</small></strong>
            <span class="old-price" data-pd-old>۷۹۰٬۰۰۰ تومان</span>
          </div>
        </div>
        <div class="pd-option">
          <div class="pd-option-head"><span>سایز گلدان</span><small data-pd-size-note>قطر دهانهٔ گلدان</small></div>
          <div class="size-pills">
            <button type="button" class="size-pill" data-size="12" data-price="565000" data-old="650000">۱۲ سانتی‌متر</button>
            <button type="button" class="size-pill on" data-size="16" data-price="685000" data-old="790000">۱۶ سانتی‌متر</button>
            <button type="button" class="size-pill" data-size="20" data-price="845000" data-old="975000">۲۰ سانتی‌متر</button>
          </div>
        </div>
        <div class="pd-option">
          <div class="pd-option-head"><span>رنگ گلدان</span><small data-pd-color-note>سفالی دست‌ساز</small></div>
          <div class="color-pills">
            <button type="button" class="color-pill on" data-color="سفالی"><i class="color-dot" style="background:#C56D4D"></i>سفالی</button>
            <button type="button" class="color-pill" data-color="شیری"><i class="color-dot" style="background:#ECE8E0"></i>شیری</button>
            <button type="button" class="color-pill" data-color="ذغالی"><i class="color-dot" style="background:#454C47"></i>ذغالی</button>
          </div>
        </div>
        <div class="pd-option">
          <div class="pd-option-head"><span>تعداد</span><small>حداکثر ۱۰ عدد</small></div>
          <div class="qty pd-qty">
            <button type="button" data-qd="-1" aria-label="کاهش تعداد">{icon("minus", "sm")}</button>
            <span data-pd-qty>۱</span>
            <button type="button" data-qd="1" aria-label="افزایش تعداد">{icon("plus", "sm")}</button>
          </div>
        </div>
        <div class="care-grid">
          <div class="care-tile">{icon("sun")}<strong>نور غیرمستقیم</strong><small>کنار پنجرهٔ روشن</small></div>
          <div class="care-tile">{icon("droplet")}<strong>هفته‌ای ۱ بار</strong><small>وقتی خاک خشک شد</small></div>
          <div class="care-tile">{icon("leaf")}<strong>حدود ۸۰ سانتی‌متر</strong><small>ارتفاع گیاه</small></div>
        </div>
        <div class="pd-desc">
          <p>فیکوس الاستیکا با برگ‌های پهن و براق، یکی از مقاوم‌ترین گیاهان آپارتمانیه. این گیاه با گلدان سفالی دست‌ساز عرضه می‌شه و برای خونه‌هایی با نور غیرمستقیم و تهویهٔ مناسب انتخابی عالیه.</p>
          <p data-pd-more hidden>برای تازه‌کارها هم گزینهٔ بی‌دردسریه؛ کافیه هفته‌ای یک بار خاکش رو چک کنی و وقتی خشک شد آبیاریش کنی. برگ‌های گردوغبارگرفته رو با دستمال نمدار تمیز کن تا براق بمونه. برای خونه‌هایی که گربه یا سگ دارن هم بی‌خطره.</p>
          <a href="#" data-pd-more-toggle>بیشتر بخوانید {icon("chevron-down", "xs")}</a>
        </div>
      </div>
    </div>
    <div class="sticky-cta">
      <button type="button" class="icon-btn heart-toggle" data-wish-id="ficus" aria-label="علاقه‌مندی">{icon("heart")}</button>
      <button type="button" class="btn btn-primary" data-add-to-cart>افزودن به سبد خرید {icon("bag", "sm")}</button>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 20 — نظرات خریداران
# ---------------------------------------------------------------------------
def _stars(n, cls=""):
    out = ""
    for i in range(5):
        out += icon("star", ("on " if i < n else "") + cls)
    return out


def s20_product_reviews():
    bars = [(5, 82), (4, 12), (3, 4), (2, 2), (1, 0)]
    bars_html = ""
    for star_no, pct in bars:
        bars_html += f'''<div class="review-bar"><span>{fa(star_no)}</span><span class="bar"><i style="width:{pct}%"></i></span><span>{fa(pct)}٪</span></div>'''
    inner = f'''
    {appbar("نظرات خریداران", back="19-product-detail", right=f'<button type="button" class="icon-btn plain" data-scroll-to=".write-review" aria-label="نوشتن نظر">{icon("edit")}</button>')}
    <div class="scroll" style="padding-top:2px">
      <div class="review-summary">
        <div class="review-score">
          <strong>۴٫۸</strong>
          <div class="stars">{_stars(5)}</div>
          <small>از ۱۲۴ دیدگاه</small>
        </div>
        <div class="review-bars">{bars_html}</div>
      </div>
      <div class="section-head">
        <h2>دیدگاه‌های خریداران</h2>
        <span class="more" role="button" tabindex="0" data-cycle-labels="جدیدترین|بیشترین امتیاز" style="cursor:pointer"><span data-cycle-label>جدیدترین</span> {icon("chevron-down", "xs")}</span>
      </div>
      <div class="col gap-10" data-reviews-list>
        <article class="review-card">
          <div class="review-head">
            <span class="avatar">مر</span>
            <div><strong>مونا جعفری</strong><small>۱۲ آذر ۱۴۰۵</small></div>
            <span class="verified">{icon("check", "xs")} خرید تأییدشده</span>
          </div>
          <div class="review-stars">{_stars(5)}</div>
          <p>گیاه سالم و شادابی رسید، برگ‌هاش هیچ آسیبی نداشت. گلدان سفالی هم دقیقاً همون چیزی بود که تو عکس دیده بودم. بسته‌بندی خیلی خوب بود و راهنمای آبیاری هم داخلش گذاشته بودن.</p>
        </article>
        <article class="review-card">
          <div class="review-head">
            <span class="avatar terra">آح</span>
            <div><strong>آرمان حسینی</strong><small>۲ دی ۱۴۰۵</small></div>
            <span class="verified">{icon("check", "xs")} خرید تأییدشده</span>
          </div>
          <div class="review-stars">{_stars(4)}</div>
          <p>سایز گلدان ۱۶ رو گرفتم و واقعاً خوش‌قیمت بود. یک برگ کوچیکش موقع جابه‌جایی کمی خم شد ولی بعد از دو روز برگشت به حالت عادی. برای اتاق کار عالیه.</p>
        </article>
      </div>
      <div class="write-review">
        <h3>دیدگاهت رو بنویس</h3>
        <div class="write-stars" aria-label="امتیاز شما">{_stars(5)}</div>
        <div class="input-wrap" style="align-items:flex-start;padding:0 12px;min-height:76px">
          <textarea class="input" rows="2" data-review-text placeholder="از تجربه‌ات با این گیاه بنویس..."></textarea>
        </div>
        <button type="button" class="btn btn-primary" style="margin-top:10px;min-height:48px" data-review-submit>ثبت دیدگاه {icon("arrow-left", "sm")}</button>
      </div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 21 — سبد خرید
# ---------------------------------------------------------------------------
def _cart_item_static(name, img_name, opt, price, qty="۱", key=""):
    return f'''<div class="cart-item" data-key="{key}">
        <div class="cart-thumb">{img(img_name, name)}</div>
        <div class="cart-info">
          <h3>{name}</h3>
          <span class="cart-opt">{opt}</span>
          <div class="cart-bottom">
            <div class="qty">
              <button type="button" data-qty="-1" aria-label="کاهش تعداد">{icon("minus", "sm")}</button>
              <span>{qty}</span>
              <button type="button" data-qty="1" aria-label="افزایش تعداد">{icon("plus", "sm")}</button>
            </div>
            <span class="price">{price} <small>تومان</small></span>
          </div>
        </div>
        <button type="button" class="cart-trash" data-cart-remove aria-label="حذف کالا">{icon("trash")}</button>
      </div>'''


def s21_cart():
    static_items = _cart_item_static("فیکوس الاستیکا", "plant-ficus.webp", "گلدان سفالی · سایز ۱۶ سانتی‌متر", "۶۸۵٬۰۰۰", "۱", "ficus|16|سفالی")
    static_items += _cart_item_static("خاک کاکتوس و ساکولنت", "soil-cactus.webp", "کیسهٔ ۲ کیلوگرمی", "۹۸٬۰۰۰", "۱", "soil")
    inner = f'''
    {appbar("سبد خرید", back="14-category-list", subtitle='<span data-cart-subtitle>۲ کالا</span>', right='<button type="button" class="btn-text" data-cart-clear>حذف همه</button>')}
    <div class="scroll" style="padding-top:2px">
      <div data-cart-list>{static_items}</div>
      <div data-cart-promo>
        <div class="promo-applied">
          <span class="row gap-8">{icon("check-circle")} کد تخفیف <b style="direction:ltr;letter-spacing:.4px">GOL10</b> اعمال شد</span>
          <span style="display:inline-flex;align-items:center;gap:6px">−۷۸٬۳۰۰ تومان <button type="button" class="btn-text" style="min-height:26px;color:var(--green);padding:0" data-promo-remove aria-label="حذف کد تخفیف">{icon("x", "xs")}</button></span>
        </div>
      </div>
      <div data-cart-summary>
        <div class="summary">
          <div class="summary-row"><span>جمع کالاها (۲ مورد)</span><strong>۷۸۳٬۰۰۰ تومان</strong></div>
          <div class="summary-row discount"><span>تخفیف کد GOL10</span><strong>−۷۸٬۳۰۰ تومان</strong></div>
          <div class="summary-row"><span>هزینه ارسال</span><strong>۴۹٬۰۰۰ تومان</strong></div>
          <div class="summary-row summary-total"><span>مبلغ قابل پرداخت</span><strong>۷۵۳٬۷۰۰ تومان</strong></div>
        </div>
      </div>
      <div class="ship-progress" data-cart-ship>
        <p><span>۲۹۵٬۳۰۰ تومان تا ارسال رایگان</span><span>۷۰٪</span></p>
        <div class="track"><i style="width:70%"></i></div>
      </div>
      <div class="alert alert-green" style="margin-top:13px">
        {icon("shield", "sm")}
        <div>ارسال امن با بسته‌بندی مخصوص گیاه؛ امکان لغو رایگان تا ۲ ساعت بعد از ثبت سفارش.</div>
      </div>
    </div>
    <div class="sticky-cta">
      <div class="cta-price"><small>قابل پرداخت</small><strong data-cart-cta>۷۵۳٬۷۰۰ تومان</strong></div>
      <a class="btn btn-primary" {go("23-checkout")}>ادامه و ثبت سفارش {icon("arrow-left", "sm")}</a>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 22 — سبد خرید خالی
# ---------------------------------------------------------------------------
def s22_cart_empty():
    inner = f'''
    {appbar("سبد خرید", back="12-home-logged-in")}
    <div class="scroll">
      <div class="empty-cart">
        <div class="empty-visual">
          {img("pot-terracotta.webp", "گلدان سفالی خالی")}
          <span class="bag-float">{icon("bag")}</span>
        </div>
        <h2>سبدت هنوز خالیه</h2>
        <p>یه سر به گیاه‌های پرفروش بزن؛ حتماً یه هم‌خونهٔ سبز خوش‌قیافه پیدا می‌کنی.</p>
        {link("14-category-list", "دیدن گیاه‌ها " + icon("arrow-left", "sm"), "btn btn-primary")}
        {link("28-wishlist", "رفتن به علاقه‌مندی‌ها", "btn-text")}
      </div>
      <div class="section-head">
        <h2>پیشنهادهای امروز</h2>
        {link("14-category-list", "همه " + icon("arrow-left", "xs"), "more")}
      </div>
      <div class="product-grid">
        {product_card("سانسوریا شمشیری", "plant-sansevieria.webp", "۳۱۰٬۰۰۰", cat="گیاه مقاوم", rating="۴٫۸", count="۷۱", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("گلدان سفالی دست‌ساز", "pot-terracotta.webp", "۱۴۵٬۰۰۰", cat="گلدان سفالی", heart="به علاقه‌مندی‌ها اضافه شد")}
      </div>
    </div>
    {bottom_nav("cart", cart_count="")}'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 23 — تکمیل سفارش
# ---------------------------------------------------------------------------
def s23_checkout():
    inner = f'''
    {appbar("تکمیل سفارش", back="21-cart", subtitle="آخرین قدم تا رسیدن گیاه‌ها", right=link("21-cart", icon("bag"), "icon-btn plain", 'aria-label="سبد خرید"'))}
    <div class="scroll" style="padding-top:2px">
      <div class="steps" aria-label="مراحل سفارش">
        <div class="step done"><i>{icon("check")}</i><span>آدرس</span></div>
        <div class="step done"><i>{icon("check")}</i><span>زمان ارسال</span></div>
        <div class="step on"><i></i><span>پرداخت</span></div>
      </div>
      <div class="checkout-section">
        <div class="checkout-head">
          <h2><span class="step-num">۱</span> آدرس تحویل</h2>
          {link("29-addresses", "تغییر", "edit-link")}
        </div>
        <div class="address-card selected">
          <span class="pin-box">{icon("map-pin")}</span>
          <div style="flex:1;min-width:0">
            <strong>مونا جعفری <span class="badge badge-soft" style="font-size:9px;min-height:20px;margin-right:3px">خانه</span></strong>
            <p>بیرجند، خیابان معلم، کوچهٔ ۱۲، پلاک ۸، واحد ۲<br>شماره تماس: ۰۹۱۲ ۳۴۵ ۶۷۸۹</p>
          </div>
        </div>
      </div>
      <div class="checkout-section">
        <div class="checkout-head">
          <h2><span class="step-num">۲</span> زمان ارسال</h2>
          <span style="font-size:10px;color:var(--muted)">بازهٔ ۴ ساعته</span>
        </div>
        <div class="time-pills">
          <span class="time-pill on">امروز<small>۱۶ تا ۲۰</small></span>
          <span class="time-pill">امروز<small>۱۰ تا ۱۴</small></span>
          <span class="time-pill">فردا<small>۱۰ تا ۱۴</small></span>
        </div>
      </div>
      <div class="checkout-section">
        <div class="checkout-head">
          <h2><span class="step-num">۳</span> روش پرداخت</h2>
          <span style="font-size:10px;color:var(--muted)">پرداخت امن</span>
        </div>
        <div class="radio-list">
          <div class="radio-row on">
            <span class="radio-dot"></span>
            <div class="radio-copy"><strong>پرداخت اینترنتی</strong><small>انتقال به درگاه امن بانکی</small></div>
            <span class="radio-ic">{icon("card")}</span>
          </div>
          <div class="radio-row">
            <span class="radio-dot"></span>
            <div class="radio-copy"><strong>پرداخت در محل</strong><small>پرداخت نقدی یا کارت‌خوان هنگام تحویل</small></div>
            <span class="radio-ic">{icon("wallet")}</span>
          </div>
        </div>
      </div>
      <div data-checkout-summary>
        <div class="summary" style="margin-top:15px">
          <div class="summary-row"><span>جمع کالاها (۲ مورد)</span><strong>۷۸۳٬۰۰۰ تومان</strong></div>
          <div class="summary-row discount"><span>تخفیف کد GOL10</span><strong>−۷۸٬۳۰۰ تومان</strong></div>
          <div class="summary-row"><span>هزینه ارسال</span><strong>۴۹٬۰۰۰ تومان</strong></div>
          <div class="summary-row summary-total"><span>مبلغ قابل پرداخت</span><strong>۷۵۳٬۷۰۰ تومان</strong></div>
        </div>
      </div>
      <div class="auth-trust" style="margin-top:12px;margin-bottom:6px">{icon("lock")} اطلاعات پرداخت شما رمزنگاری می‌شود</div>
    </div>
    <div class="sticky-cta">
      <a class="btn btn-primary" href="24-payment-success.html" data-goto="24-payment-success" data-checkout-pay>{icon("lock", "sm")} <span data-pay-label>پرداخت و ثبت سفارش · ۷۵۳٬۷۰۰ تومان</span></a>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 24 — نتیجه موفق سفارش
# ---------------------------------------------------------------------------
def s24_payment_success():
    inner = f'''
    <header class="appbar">
      <span class="appbar-spacer"></span>
      <h1 style="text-align:center">رسید سفارش</h1>
      {link("12-home-logged-in", icon("x"), "icon-btn plain", 'aria-label="بستن"')}
    </header>
    <div class="success-wrap">
      <div class="success-badge">{icon("check")}</div>
      <h1>سفارش ثبت شد!</h1>
      <p>ممنون از خریدت، مونا. سفارشت با موفقیت ثبت شد و به‌زودی برای آماده‌سازی گیاه‌هات خبرت می‌کنیم.</p>
      <div class="tracking-card">
        <div><small>کد پیگیری سفارش</small><strong data-bind="tracking-code">GD-۱۴۰۵-۲۸۴۱</strong></div>
        <button type="button" class="copy-ic" data-copy="GD-۱۴۰۵-۲۸۴۱" data-copy-bind aria-label="کپی کد پیگیری">{icon("copy")}</button>
      </div>
      <div class="receipt">
        <div class="receipt-row"><span>زمان تحویل</span><strong data-bind="order-time">امروز، ۱۶ تا ۲۰</strong></div>
        <div class="receipt-row"><span>آدرس</span><strong data-bind="order-address">بیرجند، خیابان معلم، کوچهٔ ۱۲، پلاک ۸، واحد ۲</strong></div>
        <div class="receipt-row"><span>روش پرداخت</span><strong data-bind="order-payment">پرداخت اینترنتی</strong></div>
        <div class="receipt-row"><span>مبلغ پرداختی</span><strong data-bind="paid-amount" style="color:var(--green)">۷۵۳٬۷۰۰ تومان</strong></div>
      </div>
      <div class="success-actions">
        {link("27-order-detail", "پیگیری سفارش " + icon("arrow-left", "sm"), "btn btn-primary")}
        {link("12-home-logged-in", "بازگشت به فروشگاه", "btn btn-secondary")}
      </div>
      <div class="success-note">{icon("message")} رسید سفارش به شماره‌ات پیامک شد</div>
    </div>'''
    return _screen(inner)
