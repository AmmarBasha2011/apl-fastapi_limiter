"""مولّد تلقائياً — مكتبة fastapi_limiter لـ APL.

مكتبة fastapi_limiter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_limiter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_LIMITER_FUNCS = {
    "فاستابي_ليميتير_ديبيندس_معدل_ليميتير": "fastapi_limiter.depends.RateLimiter",
    "فاستابي_ليميتير_ديبيندس_ويب_سوكيت_معدل_ليميتير": "fastapi_limiter.depends.WebSocketRateLimiter",
    "فاستابي_ليميتير_ديكوراتورس_سكيب_ليميتير": "fastapi_limiter.decorators.skip_limiter",
    "فاستابي_ليميتير_رد_نداء_افتراضي_رد_نداء": "fastapi_limiter.callback.default_callback",
    "فاستابي_ليميتير_يدينتيفير_افتراضي_يدينتيفير": "fastapi_limiter.identifier.default_identifier",
}

FASTAPI_LIMITER_CONSTS = {
    "فاستابي_ليميتير_رد_نداء_HTTP_429_TOO_MANY_ريكويستس": "fastapi_limiter.callback.HTTP_429_TOO_MANY_REQUESTS",
}

IMPORT_MODULES = ['fastapi_limiter', 'fastapi_limiter.callback', 'fastapi_limiter.decorators', 'fastapi_limiter.depends', 'fastapi_limiter.identifier']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_limiter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_LIMITER_HELP = [
    "# fastapi_limiter - مكتبة fastapi_limiter للغة APL",
]

_FASTAPI_LIMITER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_limiter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_LIMITER_CONSTS:
        return FASTAPI_LIMITER_CONSTS[word]
    if word in FASTAPI_LIMITER_FUNCS:
        return FASTAPI_LIMITER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_LIMITER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_LIMITER_TOKEN.sub(_fastapi_limiter_replace, text)
