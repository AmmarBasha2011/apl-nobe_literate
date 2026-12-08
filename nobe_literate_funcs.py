"""مولّد تلقائياً — مكتبة nobe_literate لـ APL.

مكتبة nobe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nobe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOBE_LITERATE_FUNCS = {
    "نوب_بلوك": "nobe.Block",
    "نوب_بلوك_إلى_جسون": "nobe.Block.to_json",
    "نوب_دوك": "nobe.Doc",
    "نوب_دوك_أضف": "nobe.Doc.add",
    "نوب_دوك_إلى_جسون": "nobe.Doc.to_json",
    "نوب_دوك_إلى_هتمل": "nobe.Doc.to_html",
    "نوب_دوك_ساف": "nobe.Doc.save",
    "نوب_دوك_كود": "nobe.Doc.code",
    "نوب_دوك_موديل_بوست_ينيت": "nobe.Doc.model_post_init",
    "نوب_دوك_نص": "nobe.Doc.text",
    "نوب_ساورك_جيتساورك": "nobe.source.getsource",
    "نوب_كود": "nobe.Code",
    "نوب_كود_2": "nobe.code",
    "نوب_كود_إلى_هتمل": "nobe.Code.to_html",
    "نوب_نص": "nobe.Text",
    "نوب_نص_2": "nobe.text",
    "نوب_نص_إلى_هتمل": "nobe.Text.to_html",
}

NOBE_LITERATE_CONSTS = {
}

IMPORT_MODULES = ['nobe', 'nobe.source']
IMPORT_CHECK = r"(?<![\w.])(?:nobe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOBE_LITERATE_HELP = [
    "# nobe_literate - مكتبة nobe للغة APL",
]

_NOBE_LITERATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nobe_literate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOBE_LITERATE_CONSTS:
        return NOBE_LITERATE_CONSTS[word]
    if word in NOBE_LITERATE_FUNCS:
        return NOBE_LITERATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOBE_LITERATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOBE_LITERATE_TOKEN.sub(_nobe_literate_replace, text)
