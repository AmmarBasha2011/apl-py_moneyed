"""مولّد تلقائياً — مكتبة py_moneyed لـ APL.

مكتبة moneyed للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية moneyed، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_MONEYED_FUNCS = {
    "مونيد_كلاسيس_أضف_كورينسي": "moneyed.classes.add_currency",
    "مونيد_كلاسيس_جلب_كاونتري_اسم": "moneyed.classes.get_country_name",
    "مونيد_كلاسيس_جلب_كورينسي": "moneyed.classes.get_currency",
    "مونيد_كلاسيس_جلب_كورينسيس_من_كاونتري": "moneyed.classes.get_currencies_of_country",
    "مونيد_كلاسيس_سوبورتس_نيج": "moneyed.classes.SupportsNeg",
    "مونيد_كلاسيس_فورك_ديسيمال": "moneyed.classes.force_decimal",
    "مونيد_كلاسيس_قائمة_كل_كورينسيس": "moneyed.classes.list_all_currencies",
    "مونيد_كلاسيس_كورينسي": "moneyed.classes.Currency",
    "مونيد_كلاسيس_كورينسي_جلب_اسم": "moneyed.classes.Currency.get_name",
    "مونيد_كلاسيس_كورينسي_دويس_نوت_يكسيست": "moneyed.classes.CurrencyDoesNotExist",
    "مونيد_كلاسيس_موني": "moneyed.classes.Money",
    "مونيد_كلاسيس_موني_جلب_اماونت_ين_سوب_ونيت": "moneyed.classes.Money.get_amount_in_sub_unit",
    "مونيد_كلاسيس_موني_راوند": "moneyed.classes.Money.round",
    "مونيد_كلاسيس_موني_كومباريسون_خطأ": "moneyed.classes.MoneyComparisonError",
    "مونيد_ل_10_ن_فورمات_موني": "moneyed.l10n.format_money",
    "مونيد_وتيلس_مخزّن_بروبيرتي": "moneyed.utils.cached_property",
}

PY_MONEYED_CONSTS = {
    "مونيد_TYPE_تشيكينج": "moneyed.TYPE_CHECKING",
    "مونيد_كلاسيس_TYPE_تشيكينج": "moneyed.classes.TYPE_CHECKING",
    "مونيد_ل_10_ن_LC_نوميريك": "moneyed.l10n.LC_NUMERIC",
    "مونيد_ل_10_ن_TYPE_تشيكينج": "moneyed.l10n.TYPE_CHECKING",
    "مونيد_وتيلس_TYPE_تشيكينج": "moneyed.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['moneyed', 'moneyed.classes', 'moneyed.l10n', 'moneyed.utils']
IMPORT_CHECK = r"(?<![\w.])(?:moneyed)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_MONEYED_HELP = [
    "# py_moneyed - مكتبة moneyed للغة APL",
]

_PY_MONEYED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_moneyed_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_MONEYED_CONSTS:
        return PY_MONEYED_CONSTS[word]
    if word in PY_MONEYED_FUNCS:
        return PY_MONEYED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_MONEYED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_MONEYED_TOKEN.sub(_py_moneyed_replace, text)
