"""مولّد تلقائياً — مكتبة thumbnails لـ APL.

مكتبة thumbnails للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية thumbnails، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THUMBNAILS_FUNCS = {
    "ثامبنايلز_بروسيسورس_أضف_واتيرمارك": "thumbnails.processors.add_watermark",
    "ثامبنايلز_بروسيسورس_بروسيس": "thumbnails.processors.process",
    "ثامبنايلز_بروسيسورس_دوّر": "thumbnails.processors.rotate",
    "ثامبنايلز_بروسيسورس_ريسيز": "thumbnails.processors.resize",
    "ثامبنايلز_بروسيسورس_ضبط_كواليتي": "thumbnails.processors.set_quality",
    "ثامبنايلز_بروسيسورس_فليب": "thumbnails.processors.flip",
    "ثامبنايلز_بروسيسورس_كروب": "thumbnails.processors.crop",
    "ثامبنايلز_بوست_بروسيسورس_بروسيس": "thumbnails.post_processors.process",
    "ثامبنايلز_بوست_بروسيسورس_جلب_ور_إنشاء_تيمب_دير": "thumbnails.post_processors.get_or_create_temp_dir",
    "ثامبنايلز_بوست_بروسيسورس_وبتيميز": "thumbnails.post_processors.optimize",
    "ثامبنايلز_كومبات_اس_نص": "thumbnails.compat.as_text",
    "ثامبنايلز_ميجراتيونس_0001_ينيتيال_ميجراتيون": "thumbnails.migrations.0001_initial.Migration",
    "ثامبنايلز_وتيلس_بارس_بروسيسورس": "thumbnails.utils.parse_processors",
    "ثامبنايلز_وتيلس_يمبورت_اتريبوت": "thumbnails.utils.import_attribute",
}

THUMBNAILS_CONSTS = {
    "ثامبنايلز_كومبات_PY2": "thumbnails.compat.PY2",
    "ثامبنايلز_كومبات_PY3": "thumbnails.compat.PY3",
}

IMPORT_MODULES = ['thumbnails', 'thumbnails.compat', 'thumbnails.migrations.0001_initial', 'thumbnails.post_processors', 'thumbnails.processors', 'thumbnails.utils']
IMPORT_CHECK = r"(?<![\w.])(?:thumbnails)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THUMBNAILS_HELP = [
    "# thumbnails - مكتبة thumbnails للغة APL",
]

_THUMBNAILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _thumbnails_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THUMBNAILS_CONSTS:
        return THUMBNAILS_CONSTS[word]
    if word in THUMBNAILS_FUNCS:
        return THUMBNAILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THUMBNAILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THUMBNAILS_TOKEN.sub(_thumbnails_replace, text)
