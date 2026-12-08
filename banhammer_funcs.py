"""مولّد تلقائياً — مكتبة banhammer لـ APL.

مكتبة banhammer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية banhammer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BANHAMMER_FUNCS = {
    "بانهامير_جينيراتور_جينيراتور": "banhammer.generator.Generator",
    "بانهامير_جينيراتور_جينيراتور_جد_كويفس": "banhammer.generator.Generator.find_coeffs",
    "بانهامير_جينيراتور_جينيراتور_جلب_انتشور_بوينتس": "banhammer.generator.Generator.get_anchor_points",
    "بانهامير_جينيراتور_جينيراتور_دراو_اوتلين": "banhammer.generator.Generator.draw_outline",
    "بانهامير_جينيراتور_جينيراتور_مولتيبلي_كوردس": "banhammer.generator.Generator.multiply_coords",
    "بانهامير_جينيراتور_جينيراتور_يماج_جين": "banhammer.generator.Generator.image_gen",
    "بانهامير_فيرسيون_معلومات": "banhammer.VersionInfo",
}

BANHAMMER_CONSTS = {
}

IMPORT_MODULES = ['banhammer', 'banhammer.generator']
IMPORT_CHECK = r"(?<![\w.])(?:banhammer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BANHAMMER_HELP = [
    "# banhammer - مكتبة banhammer للغة APL",
]

_BANHAMMER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _banhammer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BANHAMMER_CONSTS:
        return BANHAMMER_CONSTS[word]
    if word in BANHAMMER_FUNCS:
        return BANHAMMER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BANHAMMER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BANHAMMER_TOKEN.sub(_banhammer_replace, text)
