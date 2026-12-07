"""مولّد تلقائياً — مكتبة sift لـ APL.

مكتبة sift للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sift، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIFT_FUNCS = {
    "سيفت_كلينت_ريسبونس": "sift.client.Response",
    "سيفت_كلينت_ريسبونس_هل_وك": "sift.client.Response.is_ok",
    "سيفت_كلينت_كلينت": "sift.client.Client",
    "سيفت_كلينت_كلينت_إنشاء_بسب_ميرتشانت_بروفيل": "sift.client.Client.create_psp_merchant_profile",
    "سيفت_كلينت_كلينت_ابلي_سيسيون_ديسيسيون": "sift.client.Client.apply_session_decision",
    "سيفت_كلينت_كلينت_ابلي_كونتينت_ديسيسيون": "sift.client.Client.apply_content_decision",
    "سيفت_كلينت_كلينت_ابلي_وردير_ديسيسيون": "sift.client.Client.apply_order_decision",
    "سيفت_كلينت_كلينت_ابلي_وسير_ديسيسيون": "sift.client.Client.apply_user_decision",
    "سيفت_كلينت_كلينت_تراك": "sift.client.Client.track",
    "سيفت_كلينت_كلينت_جلب_ا_بسب_ميرتشانت_بروفيل": "sift.client.Client.get_a_psp_merchant_profile",
    "سيفت_كلينت_كلينت_جلب_بسب_ميرتشانت_بروفيليس": "sift.client.Client.get_psp_merchant_profiles",
    "سيفت_كلينت_كلينت_جلب_ديسيسيونس": "sift.client.Client.get_decisions",
    "سيفت_كلينت_كلينت_جلب_سيسيون_ديسيسيونس": "sift.client.Client.get_session_decisions",
    "سيفت_كلينت_كلينت_جلب_كونتينت_ديسيسيونس": "sift.client.Client.get_content_decisions",
    "سيفت_كلينت_كلينت_جلب_وردير_ديسيسيونس": "sift.client.Client.get_order_decisions",
    "سيفت_كلينت_كلينت_جلب_وركفلو_ستاتوس": "sift.client.Client.get_workflow_status",
    "سيفت_كلينت_كلينت_جلب_وسير_ديسيسيونس": "sift.client.Client.get_user_decisions",
    "سيفت_كلينت_كلينت_جلب_وسير_سكور": "sift.client.Client.get_user_score",
    "سيفت_كلينت_كلينت_حدّث_بسب_ميرتشانت_بروفيل": "sift.client.Client.update_psp_merchant_profile",
    "سيفت_كلينت_كلينت_ريسكور_وسير": "sift.client.Client.rescore_user",
    "سيفت_كلينت_كلينت_سكور": "sift.client.Client.score",
    "سيفت_كلينت_كلينت_فيريفيكاتيون_تشيك": "sift.client.Client.verification_check",
    "سيفت_كلينت_كلينت_فيريفيكاتيون_ريسيند": "sift.client.Client.verification_resend",
    "سيفت_كلينت_كلينت_فيريفيكاتيون_سيند": "sift.client.Client.verification_send",
    "سيفت_كلينت_كلينت_لابيل": "sift.client.Client.label",
    "سيفت_كلينت_كلينت_ونلابيل": "sift.client.Client.unlabel",
    "سيفت_وتيلس_ديسيمال_ينكودير": "sift.utils.DecimalEncoder",
    "سيفت_وتيلس_ديسيمال_ينكودير_افتراضي": "sift.utils.DecimalEncoder.default",
    "سيفت_وتيلس_كوت_مسار": "sift.utils.quote_path",
    "سيفت_يكسيبتيونس_ابي_استثناء": "sift.exceptions.ApiException",
}

SIFT_CONSTS = {
    "سيفت_فيرسيون": "sift.VERSION",
    "سيفت_فيرسيون_API_فيرسيون": "sift.version.API_VERSION",
    "سيفت_فيرسيون_فيرسيون": "sift.version.VERSION",
    "سيفت_كلينت_API_URL": "sift.client.API_URL",
    "سيفت_كلينت_API_فيرسيون": "sift.client.API_VERSION",
    "سيفت_كلينت_فيرسيون": "sift.client.VERSION",
    "سيفت_كونستانتس_API_URL": "sift.constants.API_URL",
}

IMPORT_MODULES = ['sift', 'sift.client', 'sift.constants', 'sift.exceptions', 'sift.utils', 'sift.version']
IMPORT_CHECK = r"(?<![\w.])(?:sift)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIFT_HELP = [
    "# sift - مكتبة sift للغة APL",
]

_SIFT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sift_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIFT_CONSTS:
        return SIFT_CONSTS[word]
    if word in SIFT_FUNCS:
        return SIFT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIFT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIFT_TOKEN.sub(_sift_replace, text)
