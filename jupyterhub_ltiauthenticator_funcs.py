"""مولّد تلقائياً — مكتبة jupyterhub_ltiauthenticator لـ APL.

مكتبة ltiauthenticator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ltiauthenticator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTERHUB_LTIAUTHENTICATOR_FUNCS = {
    "لتياوثينتيكاتور_لتي_11_اوث_LTI_11_اوثينتيكاتور": "ltiauthenticator.lti11.auth.LTI11Authenticator",
    "لتياوثينتيكاتور_لتي_11_اوث_LTI_11_اوثينتيكاتور_اوثينتيكات": "ltiauthenticator.lti11.auth.LTI11Authenticator.authenticate",
    "لتياوثينتيكاتور_لتي_11_اوث_LTI_11_اوثينتيكاتور_جلب_هاندليرس": "ltiauthenticator.lti11.auth.LTI11Authenticator.get_handlers",
    "لتياوثينتيكاتور_لتي_11_اوث_LTI_11_اوثينتيكاتور_جلب_وري_ستشيم": "ltiauthenticator.lti11.auth.LTI11Authenticator.get_uri_scheme",
    "لتياوثينتيكاتور_لتي_11_اوث_LTI_11_اوثينتيكاتور_لوجين_ورل": "ltiauthenticator.lti11.auth.LTI11Authenticator.login_url",
    "لتياوثينتيكاتور_لتي_11_فاليداتور_LTI_11_لاونتش_فاليداتور": "ltiauthenticator.lti11.validator.LTI11LaunchValidator",
    "لتياوثينتيكاتور_لتي_11_فاليداتور_LTI_11_لاونتش_فاليداتور_فاليدات_لاونتش_ريكويست": "ltiauthenticator.lti11.validator.LTI11LaunchValidator.validate_launch_request",
    "لتياوثينتيكاتور_لتي_11_هاندليرس_LTI_11_إعداد_هاندلير": "ltiauthenticator.lti11.handlers.LTI11ConfigHandler",
    "لتياوثينتيكاتور_لتي_11_هاندليرس_LTI_11_إعداد_هاندلير_جلب": "ltiauthenticator.lti11.handlers.LTI11ConfigHandler.get",
    "لتياوثينتيكاتور_لتي_11_هاندليرس_LTI_11_اوثينتيكات_هاندلير": "ltiauthenticator.lti11.handlers.LTI11AuthenticateHandler",
    "لتياوثينتيكاتور_لتي_11_هاندليرس_LTI_11_اوثينتيكات_هاندلير_بوست": "ltiauthenticator.lti11.handlers.LTI11AuthenticateHandler.post",
    "لتياوثينتيكاتور_لتي_11_هاندليرس_LTI_11_اوثينتيكات_هاندلير_تشيك_كسرف_كوكي": "ltiauthenticator.lti11.handlers.LTI11AuthenticateHandler.check_xsrf_cookie",
    "لتياوثينتيكاتور_لتي_11_هاندليرس_LTI_11_اوثينتيكات_هاندلير_ضبط_لوجين_كوكي": "ltiauthenticator.lti11.handlers.LTI11AuthenticateHandler.set_login_cookie",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI_13_اوثينتيكاتور": "ltiauthenticator.lti13.auth.LTI13Authenticator",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI_13_اوثينتيكاتور_إعداد_جسون_ورل": "ltiauthenticator.lti13.auth.LTI13Authenticator.config_json_url",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI_13_اوثينتيكاتور_اوثينتيكات": "ltiauthenticator.lti13.auth.LTI13Authenticator.authenticate",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI_13_اوثينتيكاتور_جلب_هاندليرس": "ltiauthenticator.lti13.auth.LTI13Authenticator.get_handlers",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI_13_اوثينتيكاتور_جلب_وري_ستشيم": "ltiauthenticator.lti13.auth.LTI13Authenticator.get_uri_scheme",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI_13_اوثينتيكاتور_جلب_وسيرنام": "ltiauthenticator.lti13.auth.LTI13Authenticator.get_username",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI_13_اوثينتيكاتور_رد_نداء_ورل": "ltiauthenticator.lti13.auth.LTI13Authenticator.callback_url",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI_13_اوثينتيكاتور_لوجين_ورل": "ltiauthenticator.lti13.auth.LTI13Authenticator.login_url",
    "لتياوثينتيكاتور_لتي_13_خطأ_توكين_خطأ": "ltiauthenticator.lti13.error.TokenError",
    "لتياوثينتيكاتور_لتي_13_خطأ_فاليداتيون_خطأ": "ltiauthenticator.lti13.error.ValidationError",
    "لتياوثينتيكاتور_لتي_13_خطأ_لوجين_خطأ": "ltiauthenticator.lti13.error.LoginError",
    "لتياوثينتيكاتور_لتي_13_خطأ_ميسينج_ريكويريد_ارجومينت_خطأ": "ltiauthenticator.lti13.error.MissingRequiredArgumentError",
    "لتياوثينتيكاتور_لتي_13_خطأ_ينفاليد_اودينك_خطأ": "ltiauthenticator.lti13.error.InvalidAudienceError",
    "لتياوثينتيكاتور_لتي_13_خطأ_ينكوريكت_قيمة_خطأ": "ltiauthenticator.lti13.error.IncorrectValueError",
    "لتياوثينتيكاتور_لتي_13_فاليداتور_LTI_13_لاونتش_فاليداتور": "ltiauthenticator.lti13.validator.LTI13LaunchValidator",
    "لتياوثينتيكاتور_لتي_13_فاليداتور_LTI_13_لاونتش_فاليداتور_فاليدات_ازب_كليم": "ltiauthenticator.lti13.validator.LTI13LaunchValidator.validate_azp_claim",
    "لتياوثينتيكاتور_لتي_13_فاليداتور_LTI_13_لاونتش_فاليداتور_فاليدات_اوث_ريسبونس": "ltiauthenticator.lti13.validator.LTI13LaunchValidator.validate_auth_response",
    "لتياوثينتيكاتور_لتي_13_فاليداتور_LTI_13_لاونتش_فاليداتور_فاليدات_لوجين_ريكويست": "ltiauthenticator.lti13.validator.LTI13LaunchValidator.validate_login_request",
    "لتياوثينتيكاتور_لتي_13_فاليداتور_LTI_13_لاونتش_فاليداتور_فاليدات_يد_توكين": "ltiauthenticator.lti13.validator.LTI13LaunchValidator.validate_id_token",
    "لتياوثينتيكاتور_لتي_13_فاليداتور_LTI_13_لاونتش_فاليداتور_فيريفي_اند_ديكود_جوت": "ltiauthenticator.lti13.validator.LTI13LaunchValidator.verify_and_decode_jwt",
    "لتياوثينتيكاتور_لتي_13_فاليداتور_نو": "ltiauthenticator.lti13.validator.now",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_إعداد_هاندلير": "ltiauthenticator.lti13.handlers.LTI13ConfigHandler",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_إعداد_هاندلير_جلب": "ltiauthenticator.lti13.handlers.LTI13ConfigHandler.get",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير_بوست": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler.post",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير_تشيك_حالة": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler.check_state",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير_تشيك_كسرف_كوكي": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler.check_xsrf_cookie",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير_تشيك_نونك": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler.check_nonce",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير_جلب": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler.get",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير_جلب_التالي_ورل": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler.get_next_url",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير_ديكود_اند_فاليدات_لاونتش_ريكويست": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler.decode_and_validate_launch_request",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_رد_نداء_هاندلير_ريديريكت_إلى_التالي_ورل": "ltiauthenticator.lti13.handlers.LTI13CallbackHandler.redirect_to_next_url",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_اوثوريز_ريديريكت": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.authorize_redirect",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_بوست": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.post",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_تشيك_كسرف_كوكي": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.check_xsrf_cookie",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_جلب": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.get",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_جلب_حالة": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.get_state",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_جلب_ريديريكت_وري": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.get_redirect_uri",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_جينيرات_حالة": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.generate_state",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_جينيرات_نونك": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.generate_nonce",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_ضبط_حالة_كوكي": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.set_state_cookie",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_LTI_13_لوجين_ينيت_هاندلير_ضبط_نونك_حالة_كوكي": "ltiauthenticator.lti13.handlers.LTI13LoginInitHandler.set_nonce_state_cookie",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_جلب_نونك": "ltiauthenticator.lti13.handlers.get_nonce",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_ماك_نونك_حالة": "ltiauthenticator.lti13.handlers.make_nonce_state",
    "لتياوثينتيكاتور_وتيلس_كونفيرت_ريكويست_إلى_قاموس": "ltiauthenticator.utils.convert_request_to_dict",
    "لتياوثينتيكاتور_وتيلس_وسير_هل_ا_ستودينت": "ltiauthenticator.utils.user_is_a_student",
    "لتياوثينتيكاتور_وتيلس_وسير_هل_ان_ينستروكتور": "ltiauthenticator.utils.user_is_an_instructor",
}

JUPYTERHUB_LTIAUTHENTICATOR_CONSTS = {
    "لتياوثينتيكاتور_لتي_11_تيمبلاتيس_LTI11_إعداد_تيمبلات": "ltiauthenticator.lti11.templates.LTI11_CONFIG_TEMPLATE",
    "لتياوثينتيكاتور_لتي_11_هاندليرس_LTI11_إعداد_تيمبلات": "ltiauthenticator.lti11.handlers.LTI11_CONFIG_TEMPLATE",
    "لتياوثينتيكاتور_لتي_13_اوث_LTI13_كوستوم_CLAIM": "ltiauthenticator.lti13.auth.LTI13_CUSTOM_CLAIM",
    "لتياوثينتيكاتور_لتي_13_كونستانتس_LTI13_كوستوم_CLAIM": "ltiauthenticator.lti13.constants.LTI13_CUSTOM_CLAIM",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_NONCE_STATE_كوكي_NAME": "ltiauthenticator.lti13.handlers.NONCE_STATE_COOKIE_NAME",
    "لتياوثينتيكاتور_لتي_13_هاندليرس_STATE_كوكي_NAME": "ltiauthenticator.lti13.handlers.STATE_COOKIE_NAME",
}

IMPORT_MODULES = ['ltiauthenticator', 'ltiauthenticator.lti11.auth', 'ltiauthenticator.lti11.handlers', 'ltiauthenticator.lti11.templates', 'ltiauthenticator.lti11.validator', 'ltiauthenticator.lti13.auth', 'ltiauthenticator.lti13.constants', 'ltiauthenticator.lti13.error', 'ltiauthenticator.lti13.handlers', 'ltiauthenticator.lti13.validator', 'ltiauthenticator.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ltiauthenticator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTERHUB_LTIAUTHENTICATOR_HELP = [
    "# jupyterhub_ltiauthenticator - مكتبة ltiauthenticator للغة APL",
]

_JUPYTERHUB_LTIAUTHENTICATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyterhub_ltiauthenticator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTERHUB_LTIAUTHENTICATOR_CONSTS:
        return JUPYTERHUB_LTIAUTHENTICATOR_CONSTS[word]
    if word in JUPYTERHUB_LTIAUTHENTICATOR_FUNCS:
        return JUPYTERHUB_LTIAUTHENTICATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTERHUB_LTIAUTHENTICATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTERHUB_LTIAUTHENTICATOR_TOKEN.sub(_jupyterhub_ltiauthenticator_replace, text)
