"""مولّد تلقائياً — مكتبة chargehound لـ APL.

مكتبة chargehound للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chargehound، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHARGEHOUND_FUNCS = {
    "تشارجيهاوند_ابي_ريكويستور_API_ريكويستور": "chargehound.api_requestor.APIRequestor",
    "تشارجيهاوند_ابي_ريكويستور_API_ريكويستور_بارس_ريسبونس": "chargehound.api_requestor.APIRequestor.parse_response",
    "تشارجيهاوند_ابي_ريكويستور_API_ريكويستور_جلب_ورل": "chargehound.api_requestor.APIRequestor.get_url",
    "تشارجيهاوند_ابي_ريكويستور_API_ريكويستور_ريكويست": "chargehound.api_requestor.APIRequestor.request",
    "تشارجيهاوند_ابي_ريكويستور_API_ريكويستور_كونفيرت": "chargehound.api_requestor.APIRequestor.convert",
    "تشارجيهاوند_ابي_ريكويستور_API_ريكويستور_ماك_ريكويست": "chargehound.api_requestor.APIRequestor.make_request",
    "تشارجيهاوند_خطأ_إنشاء_تشارجيهاوند_خطأ": "chargehound.error.create_chargehound_error",
    "تشارجيهاوند_خطأ_تشارجيهاوند_اوثينتيكاتيون_خطأ": "chargehound.error.ChargehoundAuthenticationError",
    "تشارجيهاوند_خطأ_تشارجيهاوند_باد_ريكويست_خطأ": "chargehound.error.ChargehoundBadRequestError",
    "تشارجيهاوند_خطأ_تشارجيهاوند_خطأ": "chargehound.error.ChargehoundError",
    "تشارجيهاوند_ريساورسيس_ديسبوتيس": "chargehound.resources.Disputes",
    "تشارجيهاوند_ريساورسيس_ديسبوتيس_إنشاء": "chargehound.resources.Disputes.create",
    "تشارجيهاوند_ريساورسيس_ديسبوتيس_اكسيبت": "chargehound.resources.Disputes.accept",
    "تشارجيهاوند_ريساورسيس_ديسبوتيس_حدّث": "chargehound.resources.Disputes.update",
    "تشارجيهاوند_ريساورسيس_ديسبوتيس_ريتريف": "chargehound.resources.Disputes.retrieve",
    "تشارجيهاوند_ريساورسيس_ديسبوتيس_ريسبونس": "chargehound.resources.Disputes.response",
    "تشارجيهاوند_ريساورسيس_ديسبوتيس_سوبميت": "chargehound.resources.Disputes.submit",
    "تشارجيهاوند_ريساورسيس_ديسبوتيس_قائمة": "chargehound.resources.Disputes.list",
    "تشارجيهاوند_موديلس_HTTP_ريسبونس": "chargehound.models.HTTPResponse",
    "تشارجيهاوند_موديلس_باست_بيمينت": "chargehound.models.PastPayment",
    "تشارجيهاوند_موديلس_تشارجيهاوند_وبجيكت": "chargehound.models.ChargehoundObject",
    "تشارجيهاوند_موديلس_ديسبوت": "chargehound.models.Dispute",
    "تشارجيهاوند_موديلس_ريسبونس": "chargehound.models.Response",
    "تشارجيهاوند_موديلس_ضرب": "chargehound.models.Product",
    "تشارجيهاوند_موديلس_قائمة": "chargehound.models.List",
    "تشارجيهاوند_موديلس_كوريسبوندينك_عنصر": "chargehound.models.CorrespondenceItem",
}

CHARGEHOUND_CONSTS = {
    "تشارجيهاوند_ابي_ريكويستور_فيرسيون": "chargehound.api_requestor.VERSION",
}

IMPORT_MODULES = ['chargehound', 'chargehound.api_requestor', 'chargehound.error', 'chargehound.models', 'chargehound.resources', 'chargehound.version']
IMPORT_CHECK = r"(?<![\w.])(?:chargehound)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHARGEHOUND_HELP = [
    "# chargehound - مكتبة chargehound للغة APL",
]

_CHARGEHOUND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chargehound_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHARGEHOUND_CONSTS:
        return CHARGEHOUND_CONSTS[word]
    if word in CHARGEHOUND_FUNCS:
        return CHARGEHOUND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHARGEHOUND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHARGEHOUND_TOKEN.sub(_chargehound_replace, text)
