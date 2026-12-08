"""مولّد تلقائياً — مكتبة sci_cases لـ APL.

مكتبة sci_cases للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sci_cases، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCI_CASES_FUNCS = {
    "سي_كاسيس_جودجيمينت_ديتيلس_بارس_جودجيمينت_ديتيلس": "sci_cases.judgement_details.parse_judgement_details",
    "سي_كاسيس_جودجيمينت_ديتيلس_جلب_جودجيمينت": "sci_cases.judgement_details.get_judgement",
    "سي_كاسيس_كاس_بيانات_بارس_كاس_بيانات": "sci_cases.case_data.parse_case_data",
    "سي_كاسيس_كاس_بيانات_فيتش_كاس_بيانات": "sci_cases.case_data.fetch_case_data",
    "سي_كاسيس_كاس_بيانات_كاسيس_كويري": "sci_cases.case_data.cases_query",
}

SCI_CASES_CONSTS = {
}

IMPORT_MODULES = ['sci_cases', 'sci_cases.case_data', 'sci_cases.judgement_details']
IMPORT_CHECK = r"(?<![\w.])(?:sci_cases)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCI_CASES_HELP = [
    "# sci_cases - مكتبة sci_cases للغة APL",
]

_SCI_CASES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sci_cases_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCI_CASES_CONSTS:
        return SCI_CASES_CONSTS[word]
    if word in SCI_CASES_FUNCS:
        return SCI_CASES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCI_CASES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCI_CASES_TOKEN.sub(_sci_cases_replace, text)
