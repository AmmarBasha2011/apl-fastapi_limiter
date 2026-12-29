Last updated: 2026-12-04

# مكتبة fastapi_limiter للغة APL

مكتبة fastapi_limiter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastapi_limiter`.

## التثبيت

```
عمار مكتبة تحميل fastapi_limiter
```

أو من داخل مشروعك:

```apl
استورد fastapi_limiter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastapi_limiter`، فلازم تكون متسطبة:

```
pip install fastapi-limiter
```

## الكلمات اللي بتضيفها

**6 عنصراً عربياً** (الدوال: 5، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستابي_ليميتير_ديبيندس_معدل_ليميتير` | `fastapi_limiter.depends.RateLimiter` | دالة |
| `فاستابي_ليميتير_ديبيندس_ويب_سوكيت_معدل_ليميتير` | `fastapi_limiter.depends.WebSocketRateLimiter` | دالة |
| `فاستابي_ليميتير_ديكوراتورس_سكيب_ليميتير` | `fastapi_limiter.decorators.skip_limiter` | دالة |
| `فاستابي_ليميتير_رد_نداء_افتراضي_رد_نداء` | `fastapi_limiter.callback.default_callback` | دالة |
| `فاستابي_ليميتير_يدينتيفير_افتراضي_يدينتيفير` | `fastapi_limiter.identifier.default_identifier` | دالة |
| `فاستابي_ليميتير_رد_نداء_HTTP_429_TOO_MANY_ريكويستس` | `fastapi_limiter.callback.HTTP_429_TOO_MANY_REQUESTS` | ثابت |
