# -*- coding: utf-8 -*-
"""Screens 01–10: splash, onboarding, guest home and authentication flow."""
from core import *


def _screen(inner, home=True, home_light=False):
    return statusbar() + inner + (home_bar(home_light) if home else "")


# ---------------------------------------------------------------------------
# 01 — اسپلش
# ---------------------------------------------------------------------------
def s01_splash():
    return _screen(f'''
    <div class="splash-art" aria-hidden="true">
      {icon("leaf", "splash-leaf-a", 44)}
      {icon("leaf", "splash-leaf-b", 36)}
    </div>
    {img("plant-ficus.webp", "فیکوس الاستیکا در گلدان سفالی", "splash-plant")}
    <div class="splash-content">
      <div class="splash-logo-top">
        <span class="brand-mark">{icon("brand")}</span>
        <div>
          <div class="brand-name">گُلدونی<span class="dot">.</span></div>
          <span class="brand-sub">فروشگاه گل و گیاه آپارتمانی</span>
        </div>
      </div>
      <div class="splash-bottom">
        <h1>گل و گیاه،<br><em>ساده‌تر از همیشه.</em></h1>
        <p>گیاه‌های سالم، گلدون‌های دست‌ساز و راهنمای نگهداری<br>درست برای نور خونهٔ تو.</p>
        {link("02-onboarding-1", "بزن بریم " + icon("arrow-left", "sm"), "btn btn-primary")}
        <div class="splash-meta">{icon("shield", "xs")} ارسال ایمن به سراسر ایران</div>
      </div>
    </div>''')


# ---------------------------------------------------------------------------
# 02 — آنبوردینگ ۱
# ---------------------------------------------------------------------------
def s02_onboarding_1():
    return _screen(f'''
    <div class="onboarding-top">
      {brand(href="04-pre-login-home")}
      {link("04-pre-login-home", "رد شدن", "onboarding-skip")}
    </div>
    <div class="onboard-visual">
      {img("plant-monstera.webp", "برگ انجیری مونسترا در سبد حصیری", "")}
      <div class="onboard-float f1">{icon("shield")}<div>ضمانت ۴۸ ساعته<small>سلامت رسیدن گیاه</small></div></div>
      <div class="onboard-float f2">{icon("droplet")}<div>راهنمای نگهداری<small>همراه هر سفارش</small></div></div>
    </div>
    <div class="onboard-bottom">
      <div class="onboard-dots"><i class="on"></i><i></i></div>
      <h1>گیاه سالم،<br>برای <em>نور خونهٔ تو</em></h1>
      <p>هر گیاه رو با توجه به نور و فضای خونه‌ات انتخاب می‌کنیم؛ همون‌طور که باید می‌مونه و رشد می‌کنه.</p>
      <div class="onboard-care-list">
        <div class="care-line"><span class="care-ic">{icon("leaf")}</span>گیاهان پرورش‌یافته در گلخانه‌های ایران</div>
        <div class="care-line"><span class="care-ic">{icon("truck")}</span>بسته‌بندی امن و ارسال در زمان دلخواه</div>
      </div>
      {link("03-onboarding-2", "بعدی " + icon("arrow-left", "sm"), "btn btn-primary")}
    </div>''')


# ---------------------------------------------------------------------------
# 03 — آنبوردینگ ۲
# ---------------------------------------------------------------------------
def s03_onboarding_2():
    return _screen(f'''
    <div class="onboarding-top">
      {brand(href="04-pre-login-home")}
      {link("04-pre-login-home", "رد شدن", "onboarding-skip")}
    </div>
    <div class="onboard-visual" style="height:360px">
      {img("plant-zamiifolia.webp", "زاموفیلیا در گلدان ذغالی", "")}
      <div class="onboard-float f1">{icon("sun")}<div>نور غیرمستقیم<small>کنار پنجرهٔ شرقی</small></div></div>
      <div class="onboard-float f2">{icon("droplet")}<div>آبیاری بعدی<small>سه‌شنبه، ۹ صبح</small></div></div>
    </div>
    <div class="onboard-bottom">
      <div class="onboard-dots"><i></i><i class="on"></i></div>
      <h1>نگهداریش رو<br><em>ما یادت می‌دیم.</em></h1>
      <p>برای هر گیاه یه کارت نگهداری اختصاصی می‌گیری؛ از میزان نور و آبیاری تا یادآوری‌های سادهٔ روزمره.</p>
      <div class="onboard-care-list">
        <div class="care-line"><span class="care-ic">{icon("sun")}</span>راهنمای نور مناسب خونه‌ات</div>
        <div class="care-line"><span class="care-ic">{icon("droplet")}</span>یادآوری آبیاری، بدون ذهن‌درگیری</div>
        <div class="care-line"><span class="care-ic">{icon("pet")}</span>برچسب مناسب حیوان خانگی</div>
      </div>
      {link("04-pre-login-home", "بزن بریم " + icon("arrow-left", "sm"), "btn btn-primary")}
    </div>''')


# ---------------------------------------------------------------------------
# 04 — صفحه اصلی پیش از ورود (مهمان)
# ---------------------------------------------------------------------------
def s04_pre_login_home():
    guest_nav = f'''<nav class="bottom-nav" aria-label="ناوبری مهمان">
      {nav_item("04-pre-login-home", "home", "خانه", active=True)}
      {nav_item("05-login", "grid", "دسته‌بندی", locked=True)}
      {nav_item("05-login", "search", "جست‌وجو")}
      {nav_item("05-login", "bag", "سبد خرید", locked=True)}
      {nav_item("05-login", "user", "حساب من", locked=True)}
    </nav>'''
    inner = f'''
    <div class="scroll" style="padding-bottom:18px">
      <div class="home-head">
        {brand(href="04-pre-login-home")}
        {link("05-login", "ورود / ثبت‌نام", "btn btn-primary btn-sm")}
      </div>
      {link("05-login", icon("search") + '<span>دنبال چه گیاهی هستی؟</span><span class="badge badge-line" style="margin-right:auto">جست‌وجو</span>', "search-bar")}
      <a class="hero-banner" {go("05-login")}>
        {img("hero-greenhouse.webp", "گوشه‌ای از گلخانهٔ گُلدونی", "")}
        <div class="hero-copy">
          <span class="eyebrow">پیشنهاد فصل</span>
          <h2>بهار، از<br>خانه شروع می‌شه</h2>
          <p>تا ۲۰٪ تخفیف روی گیاهان آپارتمانی</p>
          <span class="hero-link">دیدن محصولات {icon("arrow-left", "xs")}</span>
        </div>
        <div class="hero-dots"><i class="on"></i><i></i><i></i></div>
      </a>
      <div class="section-head">
        <h2>دسته‌بندی‌ها</h2>
        {link("05-login", "همه " + icon("arrow-left", "xs"), "more")}
      </div>
      <div class="cat-row">
        <a class="cat-item" {go("05-login")}><span class="cat-thumb">{img("plant-ficus.webp", "گیاه آپارتمانی")}</span>آپارتمانی</a>
        <a class="cat-item" {go("05-login")}><span class="cat-thumb">{img("plant-zamiifolia.webp", "گیاه کم‌نور")}</span>کم‌نور</a>
        <a class="cat-item" {go("05-login")}><span class="cat-thumb">{img("plant-sansevieria.webp", "گیاه تصفیه‌کننده هوا")}</span>تصفیه هوا</a>
        <a class="cat-item" {go("05-login")}><span class="cat-thumb">{img("pot-ceramic.webp", "گلدان سرامیکی")}</span>گلدان</a>
      </div>
      <div class="alert alert-soft" style="margin-top:14px;align-items:center">
        <span style="width:34px;height:34px;border-radius:11px;background:var(--green-soft);color:var(--green);display:inline-flex;align-items:center;justify-content:center;flex:none">{icon("lock", "sm")}</span>
        <div style="flex:1"><strong style="display:block;font-size:11.5px;color:var(--ink)">برای خرید وارد حسابت شو</strong><span style="font-size:10.5px;color:var(--muted)">سبد خرید و علاقه‌مندی‌ها بعد از ورود فعال می‌شن.</span></div>
        {link("05-login", "ورود", "btn btn-soft btn-xs")}
      </div>
      <div class="section-head">
        <h2>پرفروش‌های این هفته</h2>
        {link("05-login", "همه " + icon("arrow-left", "xs"), "more")}
      </div>
      <div class="product-grid">
        {product_card("فیکوس الاستیکا", "plant-ficus.webp", "۶۸۵٬۰۰۰", "۷۹۰٬۰۰۰", badge="٪۱۳", heart_locked=True, target="05-login", rating="۴٫۸", count="۱۲۴")}
        {product_card("برگ انجیری مونسترا", "plant-monstera.webp", "۸۹۰٬۰۰۰", cat="گیاه آپارتمانی", badge="پرفروش", badge_cls="badge-green", heart_locked=True, target="05-login", rating="۴٫۹", count="۸۶")}
      </div>
      <div class="center-text" style="margin-top:18px">
        {link("05-login", "ورود به حساب کاربری " + icon("arrow-left", "xs"), "btn-text")}
      </div>
    </div>
    {guest_nav}'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 05 — ورود به حساب
# ---------------------------------------------------------------------------
def _password_input(input_id, placeholder="رمز عبور", value=""):
    return f'''<div class="input-wrap">
      {icon("lock")}
      <input class="input" id="{input_id}" type="password" placeholder="{placeholder}" value="{value}" autocomplete="current-password">
      <button type="button" class="password-toggle" data-toggle-password="{input_id}" aria-label="نمایش رمز">{icon("eye")}</button>
    </div>'''


def s05_login():
    inner = f'''
    <div class="auth-wrap">
      <div class="auth-top">
        {link("04-pre-login-home", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت"')}
        {brand(href="04-pre-login-home")}
      </div>
      <div class="auth-head">
        <h1>خوش برگشتی!</h1>
        <p>وارد حساب گُلدونی شو تا سفارش‌هات رو پیگیری کنی و خریدت رو تموم کنی.</p>
      </div>
      <div class="auth-form">
        <div class="field">
          <label class="field-label" for="login-id">شماره موبایل یا ایمیل</label>
          <div class="input-wrap">
            {icon("user")}
            <input class="input" id="login-id" type="text" placeholder="مثلاً ۰۹۱۲ ۳۴۵ ۶۷۸۹" autocomplete="username">
          </div>
        </div>
        <div class="field">
          <label class="field-label" for="login-password">رمز عبور</label>
          {_password_input("login-password")}
        </div>
        <div class="auth-meta-row">
          <label class="remember"><input type="checkbox" checked> من رو یادت باشه</label>
          {link("08-forgot-password", "فراموشی رمز عبور؟", "forgot")}
        </div>
        <button type="button" class="btn btn-primary auth-submit" data-login-submit>ورود به حساب {icon("arrow-left", "sm")}</button>
        <div class="auth-divider">یا</div>
        {link("04-pre-login-home", "ورود به‌عنوان مهمان", "btn btn-secondary")}
      </div>
      <div class="auth-foot">حساب نداری؟ {link("07-signup", "همین حالا ثبت‌نام کن", "")}</div>
      <div class="auth-trust">{icon("shield")} اطلاعات حساب تو پیش ما محفوظه</div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 06 — خطای ورود
# ---------------------------------------------------------------------------
def s06_login_error():
    inner = f'''
    <div class="auth-wrap">
      <div class="auth-top">
        {link("05-login", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت به ورود"')}
        {brand(href="04-pre-login-home")}
      </div>
      <div class="auth-head">
        <h1>خوش برگشتی!</h1>
        <p>وارد حساب گُلدونی شو تا سفارش‌هات رو پیگیری کنی.</p>
      </div>
      <div class="auth-form">
        <div class="alert alert-danger">
          {icon("info", "sm")}
          <div><strong style="display:block">رمز عبور یا شماره اشتباهه</strong>دوباره بررسی‌شون کن یا از لینک «فراموشی رمز عبور» استفاده کن.</div>
        </div>
        <div class="field">
          <label class="field-label" for="login-id-error">شماره موبایل یا ایمیل</label>
          <div class="input-wrap">
            {icon("user")}
            <input class="input" id="login-id-error" type="text" value="۰۹۱۲ ۳۴۵ ۶۷۸۹" autocomplete="username">
          </div>
        </div>
        <div class="field">
          <label class="field-label" for="login-password-error">رمز عبور</label>
          <div class="input-wrap error">
            {icon("lock")}
            <input class="input" id="login-password-error" type="password" value="12345678" autocomplete="current-password">
            <button type="button" class="password-toggle" data-toggle-password="login-password-error" aria-label="نمایش رمز">{icon("eye")}</button>
          </div>
          <div class="field-error">{icon("info", "xs")} رمز عبور اشتباه است</div>
        </div>
        <div class="auth-meta-row">
          <label class="remember"><input type="checkbox" checked> من رو یادت باشه</label>
          {link("08-forgot-password", "فراموشی رمز عبور؟", "forgot")}
        </div>
        <button type="button" class="btn btn-primary auth-submit" {go("05-login")}>تلاش دوباره {icon("arrow-left", "sm")}</button>
        {link("08-forgot-password", "بازیابی رمز عبور", "btn btn-secondary")}
      </div>
      <div class="auth-foot">حساب نداری؟ {link("07-signup", "ثبت‌نام کن", "")}</div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 07 — ثبت‌نام
# ---------------------------------------------------------------------------
def s07_signup():
    inner = f'''
    <div class="auth-wrap">
      <div class="auth-top">
        {link("05-login", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت"')}
        <span class="brand"><span class="brand-mark">{icon("brand")}</span></span>
      </div>
      <div class="auth-head" style="margin-top:20px">
        <h1>یه حساب تازه بساز</h1>
        <p>در چند قدم ساده عضو گُلدونی شو و اولین سفارشت رو ثبت کن.</p>
      </div>
      <div class="auth-form" style="margin-top:20px;gap:13px">
        <div class="field">
          <label class="field-label" for="signup-name">نام و نام خانوادگی</label>
          <div class="input-wrap">
            {icon("user")}
            <input class="input" id="signup-name" type="text" placeholder="مثلاً مونا جعفری" value="مونا جعفری" autocomplete="name">
          </div>
        </div>
        <div class="field">
          <label class="field-label" for="signup-phone">شماره موبایل</label>
          <div class="input-wrap">
            {icon("phone")}
            <input class="input" id="signup-phone" type="tel" placeholder="۰۹۱۲ ۰۰۰ ۰۰۰۰" value="۰۹۱۲ ۳۴۵ ۶۷۸۹" autocomplete="tel">
          </div>
        </div>
        <div class="field">
          <label class="field-label" for="signup-password">رمز عبور</label>
          <div class="input-wrap">
            {icon("lock")}
            <input class="input" id="signup-password" type="password" placeholder="حداقل ۸ کاراکتر" value="Goldoni1405" data-strength autocomplete="new-password">
            <button type="button" class="password-toggle" data-toggle-password="signup-password" aria-label="نمایش رمز">{icon("eye")}</button>
          </div>
          <div class="strength-wrap">
            <div class="strength-bars"><i class="on"></i><i class="on"></i><i class="on"></i><i></i></div>
            <div class="strength-meta"><span>قدرت رمز: <strong data-strength-label>خوب</strong></span><span data-strength-hint>۳ از ۴</span></div>
          </div>
        </div>
        <label class="check-row"><input type="checkbox" id="signup-terms" checked><span>قوانین و <a href="#" data-toast="حریم خصوصی: اطلاعات تو فقط برای پردازش و ارسال سفارش استفاده می‌شود">حریم خصوصی</a> گُلدونی رو خوندم و می‌پذیرم.</span></label>
        <button type="button" class="btn btn-primary auth-submit" data-signup-submit>ثبت‌نام و ورود {icon("arrow-left", "sm")}</button>
      </div>
      <div class="auth-foot">قبلاً حساب داشتی؟ {link("05-login", "وارد شو", "")}</div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 08 — فراموشی رمز عبور
# ---------------------------------------------------------------------------
def s08_forgot_password():
    inner = f'''
    <div class="auth-wrap">
      <div class="auth-top">
        {link("05-login", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت"')}
        {brand(href="04-pre-login-home")}
      </div>
      <div class="auth-head" style="margin-top:30px">
        <div style="width:62px;height:62px;border-radius:20px;background:var(--green-soft);color:var(--green);display:flex;align-items:center;justify-content:center;margin-bottom:16px">{icon("key", "lg")}</div>
        <h1>رمزت رو فراموش کردی؟</h1>
        <p>نگران نباش. شماره موبایل یا ایمیل حسابت رو وارد کن تا کد تأیید برات بفرستیم.</p>
      </div>
      <div class="auth-form" style="margin-top:22px">
        <div class="field">
          <label class="field-label" for="forgot-id">موبایل یا ایمیل حساب</label>
          <div class="input-wrap">
            {icon("phone")}
            <input class="input" id="forgot-id" type="text" placeholder="مثلاً ۰۹۱۲ ۳۴۵ ۶۷۸۹" value="۰۹۱۲ ۳۴۵ ۶۷۸۹">
          </div>
          <span class="field-hint">کد تأیید ۵ رقمی به همین شماره پیامک می‌شه.</span>
        </div>
        {link("09-otp-verify", "ارسال کد تأیید " + icon("arrow-left", "sm"), "btn btn-primary auth-submit")}
        {link("05-login", "یادم آمد، برگرد به ورود", "btn btn-secondary")}
      </div>
      <div class="auth-foot" style="margin-top:26px">شماره‌ات عوض شده؟ {link("25-profile", "با پشتیبانی تماس بگیر", "")}</div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 09 — کد تأیید
# ---------------------------------------------------------------------------
def s09_otp_verify():
    boxes = ""
    digits = ["۴", "۲", "۶", "۱", ""]
    for i, d in enumerate(digits):
        cls = "otp-box filled" if d else "otp-box"
        val = f' value="{d}"' if d else ""
        boxes += f'<input class="{cls}" type="text" inputmode="numeric" autocomplete="one-time-code" aria-label="رقم {fa(i + 1)}"{val}>'
    inner = f'''
    <div class="auth-wrap">
      <div class="auth-top">
        {link("08-forgot-password", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت"')}
        {brand(href="04-pre-login-home")}
      </div>
      <div class="auth-head" style="margin-top:28px">
        <h1>کد تأیید رو وارد کن</h1>
        <p>کد ۵ رقمی رو به شمارهٔ <strong style="color:var(--ink);font-weight:700;direction:ltr;display:inline-block">۰۹۱۲ ۳۴۵ ۶۷۸۹</strong> پیامک کردیم. برای امنیت حساب، کد فقط تا ۲ دقیقه معتبره.</p>
      </div>
      <div class="auth-form" style="margin-top:24px">
        <div>
          <div class="otp-label-row"><span>کد ۵ رقمی</span>{link("08-forgot-password", "تغییر شماره", "btn-text")}</div>
          <div class="otp-row">{boxes}</div>
        </div>
        <div class="otp-timer-row">
          <span><span data-otp-label-text>ارسال مجدد کد تا</span> <strong data-otp-timer>۰۱:۴۲</strong></span>
          <button type="button" class="btn-text disabled" data-otp-resend>ارسال مجدد</button>
        </div>
        <button type="button" class="btn btn-primary auth-submit" data-otp-continue>تأیید و ادامه {icon("arrow-left", "sm")}</button>
      </div>
      <div class="auth-trust" style="margin-top:22px">{icon("lock")} کد رو با کسی به اشتراک نذار</div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 10 — تعیین رمز عبور جدید
# ---------------------------------------------------------------------------
def s10_reset_password():
    inner = f'''
    <div class="auth-wrap">
      <div class="auth-top">
        {link("09-otp-verify", icon("arrow-right"), "icon-btn plain", 'aria-label="بازگشت"')}
        {brand(href="04-pre-login-home")}
      </div>
      <div class="auth-head" style="margin-top:24px">
        <h1>رمز عبور جدید</h1>
        <p>یه رمز تازه انتخاب کن که به‌راحتی حدس زده نشه. از این رمز برای ورودهای بعدی استفاده می‌کنی.</p>
      </div>
      <div class="auth-form" style="margin-top:22px;gap:15px">
        <div class="field">
          <label class="field-label" for="new-password">رمز عبور جدید</label>
          <div class="input-wrap">
            {icon("lock")}
            <input class="input" id="new-password" type="password" value="Goldoni1405" data-strength autocomplete="new-password">
            <button type="button" class="password-toggle" data-toggle-password="new-password" aria-label="نمایش رمز">{icon("eye")}</button>
          </div>
          <div class="strength-wrap">
            <div class="strength-bars"><i class="on"></i><i class="on"></i><i class="on"></i><i></i></div>
            <div class="strength-meta"><span>قدرت رمز: <strong data-strength-label>خوب</strong></span><span data-strength-hint>۳ از ۴</span></div>
          </div>
        </div>
        <div class="field">
          <label class="field-label" for="repeat-password">تکرار رمز عبور جدید</label>
          <div class="input-wrap">
            {icon("lock")}
            <input class="input" id="repeat-password" type="password" value="Goldoni1405" data-match-for="new-password" autocomplete="new-password">
            <button type="button" class="password-toggle" data-toggle-password="repeat-password" aria-label="نمایش رمز">{icon("eye")}</button>
          </div>
          <div class="field-hint" data-match-hint></div>
        </div>
        <div class="pass-rules">
          <div class="pass-rule" data-rule="len">{icon("check-circle", "xs")} حداقل ۸ کاراکتر باشد</div>
          <div class="pass-rule" data-rule="case">{icon("check-circle", "xs")} شامل حرف بزرگ و کوچک باشد</div>
          <div class="pass-rule" data-rule="digit">{icon("check-circle", "xs")} شامل عدد باشد</div>
          <div class="pass-rule todo" data-rule="old">{icon("check-circle", "xs")} با رمزهای قبلی تکرار نشود</div>
        </div>
        <button type="button" class="btn btn-primary auth-submit" data-reset-submit>ثبت رمز جدید {icon("arrow-left", "sm")}</button>
      </div>
    </div>'''
    return _screen(inner)


# ---------------------------------------------------------------------------
# 11 — تغییر رمز موفق
# ---------------------------------------------------------------------------
def s11_reset_success():
    inner = f'''
    <div class="success-screen-body">
      <div class="success-badge">{icon("check")}</div>
      <h1>رمزت با موفقیت عوض شد</h1>
      <p>یه قدم دیگه مونده؛ با رمز جدید وارد حسابت شو و خریدت رو ادامه بده.</p>
      <div class="note-box">
        {icon("shield")}
        <div>از این به بعد فقط با رمز جدید می‌تونی وارد حسابت بشی. اگر این درخواست از طرف تو نبود، همین حالا با پشتیبانی گُلدونی تماس بگیر.</div>
      </div>
      <div class="success-actions">
        {link("05-login", "بازگشت به ورود " + icon("arrow-left", "sm"), "btn btn-primary")}
      </div>
    </div>'''
    return _screen(inner)
