"""مولّد تلقائياً — مكتبة negspacy لـ APL.

مكتبة negspacy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية negspacy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEGSPACY_FUNCS = {
    "نيجسباسي_تيرمسيتس_تيرمسيت": "negspacy.termsets.termset",
    "نيجسباسي_تيرمسيتس_تيرمسيت_أضف_باتيرنس": "negspacy.termsets.termset.add_patterns",
    "نيجسباسي_تيرمسيتس_تيرمسيت_احذف_باتيرنس": "negspacy.termsets.termset.remove_patterns",
    "نيجسباسي_تيرمسيتس_تيرمسيت_جلب_باتيرنس": "negspacy.termsets.termset.get_patterns",
    "نيجسباسي_نيجاتيون_نيجيكس": "negspacy.negation.Negex",
    "نيجسباسي_نيجاتيون_نيجيكس_بروسيس_نيجاتيونس": "negspacy.negation.Negex.process_negations",
    "نيجسباسي_نيجاتيون_نيجيكس_بويلد_باتيرنس": "negspacy.negation.Negex.build_patterns",
    "نيجسباسي_نيجاتيون_نيجيكس_تيرميناتيون_باونداريس": "negspacy.negation.Negex.termination_boundaries",
    "نيجسباسي_نيجاتيون_نيجيكس_نيجيكس": "negspacy.negation.Negex.negex",
    "نيجسباسي_نيجاتيون_نيجيكس_يلد_سبانس_ويثين_باونداري": "negspacy.negation.Negex.yield_spans_within_boundary",
}

NEGSPACY_CONSTS = {
}

IMPORT_MODULES = ['negspacy', 'negspacy.negation', 'negspacy.termsets']
IMPORT_CHECK = r"(?<![\w.])(?:negspacy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEGSPACY_HELP = [
    "# negspacy - مكتبة negspacy للغة APL",
]

_NEGSPACY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _negspacy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEGSPACY_CONSTS:
        return NEGSPACY_CONSTS[word]
    if word in NEGSPACY_FUNCS:
        return NEGSPACY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEGSPACY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEGSPACY_TOKEN.sub(_negspacy_replace, text)
