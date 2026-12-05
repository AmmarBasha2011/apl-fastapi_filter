"""مولّد تلقائياً — مكتبة fastapi_filter لـ APL.

مكتبة fastapi_filter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_filter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_FILTER_FUNCS = {
    "فاستابي_صفّي_أساس_صفّي_أساس_صفّي_موديل": "fastapi_filter.base.filter.BaseFilterModel",
    "فاستابي_صفّي_أساس_صفّي_أساس_صفّي_موديل_رتّب": "fastapi_filter.base.filter.BaseFilterModel.sort",
    "فاستابي_صفّي_أساس_صفّي_أساس_صفّي_موديل_ستريب_وردير_حسب_قيم": "fastapi_filter.base.filter.BaseFilterModel.strip_order_by_values",
    "فاستابي_صفّي_أساس_صفّي_أساس_صفّي_موديل_صفّي": "fastapi_filter.base.filter.BaseFilterModel.filter",
    "فاستابي_صفّي_أساس_صفّي_أساس_صفّي_موديل_فاليدات_وردير_حسب": "fastapi_filter.base.filter.BaseFilterModel.validate_order_by",
    "فاستابي_صفّي_أساس_صفّي_أساس_صفّي_موديل_قسّم_نص": "fastapi_filter.base.filter.BaseFilterModel.split_str",
    "فاستابي_صفّي_أساس_صفّي_صفّي_ديبيندس": "fastapi_filter.base.filter.FilterDepends",
    "فاستابي_صفّي_أساس_صفّي_ويث_بريفيكس": "fastapi_filter.base.filter.with_prefix",
    "فاستابي_صفّي_كونتريب_سقلالتشيمي_صفّي_صفّي": "fastapi_filter.contrib.sqlalchemy.filter.Filter",
    "فاستابي_صفّي_كونتريب_سقلالتشيمي_صفّي_صفّي_رتّب": "fastapi_filter.contrib.sqlalchemy.filter.Filter.sort",
    "فاستابي_صفّي_كونتريب_سقلالتشيمي_صفّي_صفّي_صفّي": "fastapi_filter.contrib.sqlalchemy.filter.Filter.filter",
}

FASTAPI_FILTER_CONSTS = {
}

IMPORT_MODULES = ['fastapi_filter', 'fastapi_filter.base.filter', 'fastapi_filter.contrib.sqlalchemy.filter']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_filter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_FILTER_HELP = [
    "# fastapi_filter - مكتبة fastapi_filter للغة APL",
]

_FASTAPI_FILTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_filter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_FILTER_CONSTS:
        return FASTAPI_FILTER_CONSTS[word]
    if word in FASTAPI_FILTER_FUNCS:
        return FASTAPI_FILTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_FILTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_FILTER_TOKEN.sub(_fastapi_filter_replace, text)
