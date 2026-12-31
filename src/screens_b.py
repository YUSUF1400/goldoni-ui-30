# -*- coding: utf-8 -*-
"""Screens 12–18: logged-in home, categories, listing, search and filters."""
from core import *
from screens_a import _screen


def _section_head(title, more_label="همه", more_to="14-category-list", counter=None):
    more = link(more_to, more_label + " " + icon("arrow-left", "xs"), "more") if more_to else ""
    cnt = f'<span class="counter">{counter}</span>' if counter else ""
    return f'<div class="section-head"><h2>{title} {cnt}</h2>{more}</div>'


# ---------------------------------------------------------------------------
# 12 — صفحه اصلی بعد از ورود
# ---------------------------------------------------------------------------
def s12_home_logged_in():
    inner = f'''
    <div class="scroll" style="padding-bottom:16px">
      <div class="home-head">
        <div class="home-greet">پنجشنبه، ۱۰ دی<span style="display:block;font-size:10px;color:var(--muted);margin-bottom:2px">صبحت بخیر</span><strong>سلام، مونا</strong></div>
        <div class="home-head-actions">
          <button type="button" class="icon-btn" data-toast="اعلان تازه‌ای نداری" aria-label="اعلان‌ها" style="position:relative">{icon("bell")}<span class="dot"></span></button>
          {link("25-profile", '<span style="width:32px;height:32px;border-radius:11px;background:var(--green-soft);color:var(--green);font-size:11px;font-weight:800;display:inline-flex;align-items:center;justify-content:center">مر</span>', "icon-btn plain", 'aria-label="حساب کاربری"')}
        </div>
      </div>
      {link("15-search", icon("search") + '<span>دنبال چه گیاهی هستی؟</span><span style="margin-right:auto;display:inline-flex;align-items:center;gap:4px;font-size:10px;color:var(--muted)">' + icon("sliders", "xs") + 'فیلتر</span>', "search-bar")}
      <a class="hero-banner" {go("14-category-list")}>
        {img("hero-greenhouse.webp", "گوشه‌ای آفتابی از گلخانهٔ گُلدونی", "")}
        <div class="hero-copy">
          <span class="eyebrow">پیشنهاد زمستون</span>
          <h2>روزهای کوتاه،<br>خونهٔ سبز</h2>
          <p>تا ۲۰٪ تخفیف روی گیاهان کم‌نور</p>
          <span class="hero-link">دیدن محصولات {icon("arrow-left", "xs")}</span>
        </div>
        <div class="hero-dots"><i class="on"></i><i></i><i></i></div>
      </a>
      <div class="section-head">
        <h2>خرید بر اساس دسته‌بندی</h2>
        {link("13-categories", "همه " + icon("arrow-left", "xs"), "more")}
      </div>
      <div class="cat-row">
        <a class="cat-item" {go("14-category-list")}><span class="cat-thumb">{img("plant-ficus.webp", "گیاه آپارتمانی")}</span>آپارتمانی</a>
        <a class="cat-item" {go("14-category-list")}><span class="cat-thumb">{img("plant-zamiifolia.webp", "گیاه کم‌نور")}</span>کم‌نور</a>
        <a class="cat-item" {go("14-category-list")}><span class="cat-thumb">{img("plant-sansevieria.webp", "گیاه تصفیه‌کننده هوا")}</span>تصفیه هوا</a>
        <a class="cat-item" {go("13-categories")}><span class="cat-thumb">{img("pot-ceramic.webp", "گلدان سرامیکی")}</span>گلدان</a>
      </div>
      <div class="season-strip">
        <h2>{icon("tag", "sm")} پیشنهاد ویژه</h2>
        <span class="timer">{icon("clock", "xs")} تا پایان: <span data-countdown="8076">۰۲:۱۴:۳۶</span></span>
      </div>
      <div class="h-scroll">
        {mini_product("فیکوس الاستیکا", "plant-ficus.webp", "۶۸۵٬۰۰۰", badge=("٪۱۳", "badge-terra"))}
        {mini_product("ست گلدان سرامیکی", "pot-ceramic.webp", "۳۲۰٬۰۰۰", badge=("جدید", "badge-green"))}
        {mini_product("خاک کاکتوس ۲ کیلویی", "soil-cactus.webp", "۹۸٬۰۰۰", badge=("پرفروش", "badge-gold"))}
      </div>
      {_section_head("پرفروش‌های گُلدونی")}
      <div class="product-grid">
        {product_card("برگ انجیری مونسترا", "plant-monstera.webp", "۸۹۰٬۰۰۰", cat="گیاه آپارتمانی", badge="پرفروش", badge_cls="badge-green", rating="۴٫۹", count="۸۶", heart="برای علاقه‌مندی‌ها وارد شده‌ای")}
        {product_card("پتوس نئون", "plant-pothos.webp", "۱۸۵٬۰۰۰", old="۲۲۰٬۰۰۰", cat="گیاه رونده", badge="٪۱۶", rating="۴٫۷", count="۹۳", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("سانسوریا شمشیری", "plant-sansevieria.webp", "۳۱۰٬۰۰۰", cat="گیاه مقاوم", rating="۴٫۸", count="۷۱", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("زاموفیلیا مشکی", "plant-zamiifolia.webp", "۴۲۰٬۰۰۰", cat="مقاوم به کم‌نور", heart="به علاقه‌مندی‌ها اضافه شد")}
      </div>
    </div>
    {bottom_nav("home")}'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 13 — دسته‌بندی‌ها
# ---------------------------------------------------------------------------
def s13_categories():
    cats = [
        ("مقاوم به کم‌نور", "برای اتاق‌های بدون آفتاب مستقیم", "plant-zamiifolia.webp", "۸ محصول", False),
        ("تصفیه‌کننده هوا", "گیاهانی که هوای خونه رو تازه می‌کنن", "plant-sansevieria.webp", "۱۲ محصول", False),
        ("گلدان سفالی و سرامیکی", "دست‌ساز، با لعاب و بافت طبیعی", "pot-ceramic.webp", "۳۴ محصول", False),
        ("خاک و کود", "بستر مناسب برای هر نوع گیاه", "soil-cactus.webp", "۱۸ محصول", False),
        ("ابزار و لوازم", "آبپاش، بیلچه، قیچی و کود", "watering-can.webp", "۲۱ محصول", False),
        ("کاکتوس و ساکولنت", "کوچک، مقاوم و کم‌توقع", "soil-cactus.webp", "۹ محصول", False),
    ]
    cards = f'''<a class="category-card wide" {go("14-category-list")}>
      <div class="cat-cover">{img("plant-ficus.webp", "گیاهان آپارتمانی")}</div>
      <div class="cat-body"><div><strong>گیاهان آپارتمانی</strong><small>از فیکوس و مونسترا تا پتوس و سانسوریا</small></div><span class="badge badge-soft">۲۴ محصول</span></div>
      </a>'''
    for name, desc, img_name, count, _ in cats:
        cards += f'''<a class="category-card" {go("14-category-list")}>
          <div class="cat-cover">{img(img_name, name)}</div>
          <div class="cat-body"><div><strong>{name}</strong><small>{count}</small></div>{icon("chevron-left", "sm")}</div>
        </a>'''
    inner = f'''
    {appbar("دسته‌بندی‌ها", back="12-home-logged-in", right=link("15-search", icon("search"), "icon-btn plain", 'aria-label="جست‌وجو"'))}
    <div class="scroll">
      <p class="small muted" style="margin:0 2px 14px;line-height:1.8">هر چی برای سبز نگه‌داشتن خونه لازم داری، این‌جا دسته‌بندی شده.</p>
      <div class="category-grid">{cards}</div>
      <div class="alert alert-green" style="margin-top:16px">
        {icon("gift", "sm")}
        <div><strong style="display:block">مطمئن نیستی کدوم گیاه مناسبه؟</strong>لازم نیست حدس بزنی؛ توضیح نور و شرایط خونه‌ات رو بنویس تا راهنماییت کنیم.</div>
      </div>
    </div>
    {bottom_nav("cats")}'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 14 — لیست محصولات یک دسته
# ---------------------------------------------------------------------------
def s14_category_list():
    inner = f'''
    {appbar("گیاهان آپارتمانی", back="13-categories", subtitle="۲۴ محصول", right=f'<button type="button" class="icon-btn plain" {go("18-filters")} aria-label="فیلترها">{icon("sliders")}</button>')}
    <div class="scroll" style="padding-top:2px">
      <div class="active-filters">
        <button type="button" class="chip active" data-chip-remove>زیر ۱ میلیون تومان {icon("x", "xs")}</button>
        <button type="button" class="chip soft" data-chip-toggle>نگهداری آسان</button>
        <button type="button" class="chip chip-add" {go("18-filters")}>{icon("plus", "xs")} فیلتر جدید</button>
      </div>
      <div class="list-head-row">
        <span class="list-count">نمایش ۴ تا از ۲۴ گیاه</span>
        <div class="row gap-8">
          <button type="button" class="sort-btn" data-sort-cycle="پرفروش‌ترین|ارزان‌ترین|گران‌ترین">{icon("sort", "sm")} <span data-sort-label>پرفروش‌ترین</span> {icon("chevron-down", "xs")}</button>
          <button type="button" class="filter-btn" {go("18-filters")}>{icon("sliders", "sm")} فیلترها</button>
        </div>
      </div>
      <div class="product-grid" data-sort-grid>
        {product_card("فیکوس الاستیکا", "plant-ficus.webp", "۶۸۵٬۰۰۰", "۷۹۰٬۰۰۰", badge="٪۱۳", rating="۴٫۸", count="۱۲۴", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("برگ انجیری مونسترا", "plant-monstera.webp", "۸۹۰٬۰۰۰", cat="گیاه آپارتمانی", badge="پرفروش", badge_cls="badge-green", rating="۴٫۹", count="۸۶", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("زاموفیلیا مشکی", "plant-zamiifolia.webp", "۴۲۰٬۰۰۰", cat="مقاوم به کم‌نور", rating="۴٫۸", count="۵۷", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("پتوس نئون", "plant-pothos.webp", "۱۸۵٬۰۰۰", old="۲۲۰٬۰۰۰", cat="گیاه رونده", badge="٪۱۶", rating="۴٫۷", count="۹۳", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("سانسوریا شمشیری", "plant-sansevieria.webp", "۳۱۰٬۰۰۰", cat="گیاه مقاوم", rating="۴٫۸", count="۷۱", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("فیکوس لیراتا", "plant-ficus.webp", "۷۴۰٬۰۰۰", cat="گیاه آپارتمانی", heart="به علاقه‌مندی‌ها اضافه شد")}
      </div>
      <div class="center-text" style="margin-top:16px">
        <button type="button" class="btn btn-secondary btn-sm" data-toast="همهٔ ۲۴ محصول نمایش داده شد">نمایش محصولات بیشتر</button>
      </div>
    </div>
    {bottom_nav("cats")}'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 15 — جست‌وجو
# ---------------------------------------------------------------------------
def s15_search():
    history = ["زاموفیلیا", "گلدان سفالی", "کاکتوس", "خاک برگ"]
    hist_html = ""
    for q in history:
        hist_html += f'''<div class="history-row">
          {link("16-search-results", icon("clock") + f'<span>{q}</span>', "row grow", 'style="gap:9px;min-height:44px"')}
          <button type="button" class="btn-x" data-remove-row data-toast="از تاریخچه حذف شد" aria-label="حذف">{icon("x", "sm")}</button>
        </div>'''
    tags = ["پتوس نئون", "سانسوریا", "مونسترا", "گلدان سرامیکی", "کود مایع", "آبپاش برنجی"]
    tags_html = "".join(f'<a class="trend-tag" {go("16-search-results")}>{q}</a>' for q in tags)
    inner = f'''
    <header class="appbar" style="gap:8px">
      {link("12-home-logged-in", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت"')}
      {link("16-search-results", icon("search") + '<span>اسم گیاه، گلدان یا ابزار...</span>', "search-bar", 'style="flex:1"')}
      {link("12-home-logged-in", "لغو", "btn-text")}
    </header>
    <div class="scroll">
      <div class="row between">
        <h2 class="search-title" style="margin:0">جست‌وجوهای اخیر</h2>
        <button type="button" class="btn-text" data-clear-history>پاک کردن همه</button>
      </div>
      <div class="search-history" style="margin-top:4px">{hist_html}</div>
      <h2 class="search-title">پرتکرارترین جست‌وجوها</h2>
      <div class="trend-tags">{tags_html}</div>
      <div class="section-head">
        <h2>شاید دنبال این‌ها باشی</h2>
        <span class="more">پیشنهاد گُلدونی</span>
      </div>
      <div class="h-scroll">
        {mini_product("زاموفیلیا مشکی", "plant-zamiifolia.webp", "۴۲۰٬۰۰۰")}
        {mini_product("گلدان سفالی دست‌ساز", "pot-terracotta.webp", "۱۴۵٬۰۰۰")}
        {mini_product("خاک کاکتوس", "soil-cactus.webp", "۹۸٬۰۰۰")}
      </div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 16 — نتایج جست‌وجو
# ---------------------------------------------------------------------------
def s16_search_results():
    inner = f'''
    <header class="appbar" style="gap:8px">
      {link("15-search", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت به جست‌وجو"')}
      <div class="search-bar" style="flex:1;height:46px;background:var(--surface);color:var(--ink)">
        {icon("search")}
        <span style="flex:1;font-weight:500;color:var(--ink)">آپارتمانی</span>
        {link("15-search", icon("x", "sm"), "row center", 'style="width:28px;height:28px;border-radius:50%;background:var(--paper-2);color:var(--muted)"')}
      </div>
      {link("18-filters", icon("sliders"), "icon-btn", 'aria-label="فیلترها"')}
    </header>
    <div class="scroll" style="padding-top:2px">
      <div class="search-result-meta">
        <h2>۲۴ نتیجه برای «آپارتمانی»</h2>
        <span role="button" tabindex="0" data-sort-cycle="پرفروش‌ترین|ارزان‌ترین|گران‌ترین" style="cursor:pointer"><span data-sort-label>پرفروش‌ترین</span> {icon("chevron-down", "xs")}</span>
      </div>
      <div class="active-filters">
        <button type="button" class="chip active" data-chip-remove>نگهداری آسان {icon("x", "xs")}</button>
        <button type="button" class="chip active" data-chip-remove>نور غیرمستقیم {icon("x", "xs")}</button>
        <button type="button" class="chip chip-add" {go("18-filters")}>{icon("plus", "xs")} فیلتر</button>
      </div>
      <div class="product-grid" data-sort-grid>
        {product_card("پتوس نئون", "plant-pothos.webp", "۱۸۵٬۰۰۰", old="۲۲۰٬۰۰۰", cat="گیاه رونده", badge="٪۱۶", rating="۴٫۷", count="۹۳", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("زاموفیلیا مشکی", "plant-zamiifolia.webp", "۴۲۰٬۰۰۰", cat="مقاوم به کم‌نور", rating="۴٫۸", count="۵۷", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("سانسوریا شمشیری", "plant-sansevieria.webp", "۳۱۰٬۰۰۰", cat="گیاه مقاوم", rating="۴٫۸", count="۷۱", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("برگ انجیری مونسترا", "plant-monstera.webp", "۸۹۰٬۰۰۰", cat="گیاه آپارتمانی", badge="پرفروش", badge_cls="badge-green", rating="۴٫۹", count="۸۶", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("فیکوس الاستیکا", "plant-ficus.webp", "۶۸۵٬۰۰۰", "۷۹۰٬۰۰۰", badge="٪۱۳", rating="۴٫۸", count="۱۲۴", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("ست گلدان سرامیکی", "pot-ceramic.webp", "۳۲۰٬۰۰۰", cat="گلدان دست‌ساز", heart="به علاقه‌مندی‌ها اضافه شد")}
      </div>
    </div>
    {bottom_nav("search")}'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 17 — جست‌وجوی بدون نتیجه
# ---------------------------------------------------------------------------
def s17_search_empty():
    inner = f'''
    <header class="appbar" style="gap:8px">
      {link("15-search", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت به جست‌وجو"')}
      <div class="search-bar" style="flex:1;height:46px;background:var(--surface);color:var(--ink)">
        {icon("search")}
        <span style="flex:1;font-weight:500;color:var(--ink)">بن‌سای کاج</span>
        {link("15-search", icon("x", "sm"), "row center", 'style="width:28px;height:28px;border-radius:50%;background:var(--paper-2);color:var(--muted)"')}
      </div>
    </header>
    <div class="scroll" style="padding-top:2px">
      <div class="empty-search">
        <div class="empty-art">
          <span class="empty-blob"></span>
          {img("pot-terracotta.webp", "گلدان سفالی خالی", "")}
          <span class="empty-q">{icon("search")}</span>
        </div>
        <h2>چیزی پیدا نکردیم!</h2>
        <p>برای «بن‌سای کاج» هنوز محصولی نداریم. املا رو یه بار چک کن یا از بین این پیشنهادها یه مورد رو امتحان کن.</p>
      </div>
      <div class="chips center" style="justify-content:center;margin-top:6px">
        <a class="chip" {go("16-search-results")}>کاکتوس</a>
        <a class="chip" {go("16-search-results")}>ساکولنت</a>
        <a class="chip" {go("16-search-results")}>خاک کاکتوس</a>
        <a class="chip" {go("16-search-results")}>گلدان کوچک</a>
      </div>
      <div class="section-head">
        <h2>پیشنهادهای جایگزین</h2>
        {link("14-category-list", "همه " + icon("arrow-left", "xs"), "more")}
      </div>
      <div class="product-grid">
        {product_card("خاک کاکتوس و ساکولنت", "soil-cactus.webp", "۹۸٬۰۰۰", cat="خاک و کود", sub="کیسهٔ ۲ کیلوگرمی", heart="به علاقه‌مندی‌ها اضافه شد")}
        {product_card("گلدان سفالی دست‌ساز", "pot-terracotta.webp", "۱۴۵٬۰۰۰", cat="گلدان سفالی", sub="سایز ۱۴ سانتی‌متر", heart="به علاقه‌مندی‌ها اضافه شد")}
      </div>
      <div class="center-text" style="margin-top:13px">
        <button type="button" class="btn-text" data-toast="درخواست «بن‌سای کاج» ثبت شد">این گیاه رو ندارید؟ به ما بگو {icon("message", "xs")}</button>
      </div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 18 — فیلترها
# ---------------------------------------------------------------------------
def s18_filters():
    inner = f'''
    {appbar("فیلترها", back="14-category-list", subtitle='<span data-filter-count>۳ فیلتر فعال</span>', right='<button type="button" class="btn-text" data-filter-reset>پاک کردن</button>')}
    <div class="scroll" style="padding-top:2px">
      <div class="filter-block">
        <h3>محدوده قیمت <small>تومان</small></h3>
        <div class="price-display">
          <span>۲۰۰٬۰۰۰ تومان</span>
          <span>۱٬۵۰۰٬۰۰۰ تومان</span>
        </div>
        <div class="range-track" aria-hidden="true"><span class="range-fill"></span><span class="range-knob a"></span><span class="range-knob b"></span></div>
        <div class="chips" data-single>
          <span class="chip">زیر ۳۰۰ هزار</span>
          <span class="chip active">۳۰۰ تا ۸۰۰ هزار</span>
          <span class="chip">بیش از ۸۰۰ هزار</span>
        </div>
      </div>
      <div class="filter-block">
        <h3>نیاز نوری <small>می‌تونی چندتا انتخاب کنی</small></h3>
        <div class="chips">
          <span class="chip">کم‌نور</span>
          <span class="chip active">نور غیرمستقیم</span>
          <span class="chip">نور مستقیم</span>
          <span class="chip active">هر دو</span>
        </div>
      </div>
      <div class="filter-block">
        <h3>شرایط نگهداری</h3>
        <div class="switch-row">
          <div class="switch-copy"><strong>نگهداری آسان</strong><small>گیاهانی که با کمترین رسیدگی سرحال می‌مونن</small></div>
          <label class="toggle"><input type="checkbox" checked><span></span></label>
        </div>
        <div class="switch-row">
          <div class="switch-copy"><strong>مناسب حیوان خانگی</strong><small>برای خونه‌هایی که گربه یا سگ دارن</small></div>
          <label class="toggle"><input type="checkbox"><span></span></label>
        </div>
        <div class="switch-row">
          <div class="switch-copy"><strong>مقاوم به خشکی</strong><small>اگه یادت بره چند روز آبیاری کنی مشکلی پیش نمیاد</small></div>
          <label class="toggle"><input type="checkbox" checked><span></span></label>
        </div>
      </div>
      <div class="filter-block">
        <h3>اندازه گلدان</h3>
        <div class="size-grid" data-single>
          <span class="chip">کوچک، تا ۱۲ سانتی‌متر</span>
          <span class="chip active">متوسط، ۱۲ تا ۱۸</span>
          <span class="chip">بزرگ، بالای ۱۸</span>
        </div>
      </div>
      <div class="filter-block" style="border-bottom:none">
        <h3>رنگ گلدان</h3>
        <div class="color-pills">
          <span class="color-pill on"><i class="color-dot" style="background:#C56D4D"></i>سفالی</span>
          <span class="color-pill"><i class="color-dot" style="background:#ECE8E0"></i>شیری</span>
          <span class="color-pill"><i class="color-dot" style="background:#454C47"></i>ذغالی</span>
          <span class="color-pill"><i class="color-dot" style="background:#4A6B54"></i>سبز</span>
        </div>
      </div>
    </div>
    <div class="sticky-cta">
      <button type="button" class="btn btn-primary" {go("14-category-list")}>نمایش ۱۲ محصول {icon("arrow-left", "sm")}</button>
    </div>'''
    return _screen(inner)
