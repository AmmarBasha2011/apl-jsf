"""مولّد تلقائياً — مكتبة jsf لـ APL.

مكتبة jsf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSF_FUNCS = {
    "جسف_بارسير_JSF": "jsf.parser.JSF",
    "جسف_بارسير_JSF_إلى_جسون": "jsf.parser.JSF.to_json",
    "جسف_بارسير_JSF_بيدانتيك": "jsf.parser.JSF.pydantic",
    "جسف_بارسير_JSF_جينيرات": "jsf.parser.JSF.generate",
    "جسف_بارسير_JSF_جينيرات_اند_فاليدات": "jsf.parser.JSF.generate_and_validate",
    "جسف_بارسير_JSF_فروم_جسون": "jsf.parser.JSF.from_json",
    "جسف_ستشيما_أنواع_أساس_أساس_ستشيما": "jsf.schema_types.base.BaseSchema",
    "جسف_ستشيما_أنواع_أساس_أساس_ستشيما_إلى_بيدانتيك": "jsf.schema_types.base.BaseSchema.to_pydantic",
    "جسف_ستشيما_أنواع_أساس_أساس_ستشيما_جينيرات": "jsf.schema_types.base.BaseSchema.generate",
    "جسف_ستشيما_أنواع_أساس_أساس_ستشيما_فروم_قاموس": "jsf.schema_types.base.BaseSchema.from_dict",
    "جسف_ستشيما_أنواع_أساس_أساس_ستشيما_موديل": "jsf.schema_types.base.BaseSchema.model",
    "جسف_ستشيما_أنواع_أساس_بروفيدير_نوت_ضبط_استثناء": "jsf.schema_types.base.ProviderNotSetException",
    "جسف_ستشيما_أنواع_اري_اري": "jsf.schema_types.array.Array",
    "جسف_ستشيما_أنواع_اري_اري_جينيرات": "jsf.schema_types.array.Array.generate",
    "جسف_ستشيما_أنواع_اري_اري_فروم_قاموس": "jsf.schema_types.array.Array.from_dict",
    "جسف_ستشيما_أنواع_اري_اري_موديل": "jsf.schema_types.array.Array.model",
    "جسف_ستشيما_أنواع_الوف_كل_من": "jsf.schema_types.allof.AllOf",
    "جسف_ستشيما_أنواع_الوف_كل_من_جينيرات": "jsf.schema_types.allof.AllOf.generate",
    "جسف_ستشيما_أنواع_الوف_كل_من_فروم_قاموس": "jsf.schema_types.allof.AllOf.from_dict",
    "جسف_ستشيما_أنواع_الوف_كل_من_موديل": "jsf.schema_types.allof.AllOf.model",
    "جسف_ستشيما_أنواع_انيوف_أي_من": "jsf.schema_types.anyof.AnyOf",
    "جسف_ستشيما_أنواع_انيوف_أي_من_جينيرات": "jsf.schema_types.anyof.AnyOf.generate",
    "جسف_ستشيما_أنواع_انيوف_أي_من_فروم_قاموس": "jsf.schema_types.anyof.AnyOf.from_dict",
    "جسف_ستشيما_أنواع_انيوف_أي_من_موديل": "jsf.schema_types.anyof.AnyOf.model",
    "جسف_ستشيما_أنواع_بولين_بولين": "jsf.schema_types.boolean.Boolean",
    "جسف_ستشيما_أنواع_بولين_بولين_جينيرات": "jsf.schema_types.boolean.Boolean.generate",
    "جسف_ستشيما_أنواع_بولين_بولين_فروم_قاموس": "jsf.schema_types.boolean.Boolean.from_dict",
    "جسف_ستشيما_أنواع_بولين_بولين_موديل": "jsf.schema_types.boolean.Boolean.model",
    "جسف_ستشيما_أنواع_رقم_رقم": "jsf.schema_types.number.Number",
    "جسف_ستشيما_أنواع_رقم_رقم_جينيرات": "jsf.schema_types.number.Number.generate",
    "جسف_ستشيما_أنواع_رقم_رقم_فروم_قاموس": "jsf.schema_types.number.Number.from_dict",
    "جسف_ستشيما_أنواع_رقم_رقم_موديل": "jsf.schema_types.number.Number.model",
    "جسف_ستشيما_أنواع_رقم_ينتيجير": "jsf.schema_types.number.Integer",
    "جسف_ستشيما_أنواع_رقم_ينتيجير_جينيرات": "jsf.schema_types.number.Integer.generate",
    "جسف_ستشيما_أنواع_رقم_ينتيجير_فروم_قاموس": "jsf.schema_types.number.Integer.from_dict",
    "جسف_ستشيما_أنواع_رقم_ينتيجير_موديل": "jsf.schema_types.number.Integer.model",
    "جسف_ستشيما_أنواع_نص_تيمبورال_دوراتيون": "jsf.schema_types.string.temporal_duration",
    "جسف_ستشيما_أنواع_نص_فاك_دوراتيون": "jsf.schema_types.string.fake_duration",
    "جسف_ستشيما_أنواع_نص_موستلي_زيرو_راندينت": "jsf.schema_types.string.mostly_zero_randint",
    "جسف_ستشيما_أنواع_نص_نص": "jsf.schema_types.string.String",
    "جسف_ستشيما_أنواع_نص_نص_جينيرات": "jsf.schema_types.string.String.generate",
    "جسف_ستشيما_أنواع_نص_نص_فروم_قاموس": "jsf.schema_types.string.String.from_dict",
    "جسف_ستشيما_أنواع_نص_نص_موديل": "jsf.schema_types.string.String.model",
    "جسف_ستشيما_أنواع_نول_نول": "jsf.schema_types.null.Null",
    "جسف_ستشيما_أنواع_نول_نول_جينيرات": "jsf.schema_types.null.Null.generate",
    "جسف_ستشيما_أنواع_نول_نول_فروم_قاموس": "jsf.schema_types.null.Null.from_dict",
    "جسف_ستشيما_أنواع_نول_نول_موديل": "jsf.schema_types.null.Null.model",
    "جسف_ستشيما_أنواع_وبجيكت_بروبيرتي_ناميس": "jsf.schema_types.object.PropertyNames",
    "جسف_ستشيما_أنواع_وبجيكت_وبجيكت": "jsf.schema_types.object.Object",
    "جسف_ستشيما_أنواع_وبجيكت_وبجيكت_جينيرات": "jsf.schema_types.object.Object.generate",
    "جسف_ستشيما_أنواع_وبجيكت_وبجيكت_شاولد_كيب": "jsf.schema_types.object.Object.should_keep",
    "جسف_ستشيما_أنواع_وبجيكت_وبجيكت_فروم_قاموس": "jsf.schema_types.object.Object.from_dict",
    "جسف_ستشيما_أنواع_وبجيكت_وبجيكت_موديل": "jsf.schema_types.object.Object.model",
    "جسف_ستشيما_أنواع_ونيوف_واحد_من": "jsf.schema_types.oneof.OneOf",
    "جسف_ستشيما_أنواع_ونيوف_واحد_من_جينيرات": "jsf.schema_types.oneof.OneOf.generate",
    "جسف_ستشيما_أنواع_ونيوف_واحد_من_فروم_قاموس": "jsf.schema_types.oneof.OneOf.from_dict",
    "جسف_ستشيما_أنواع_ونيوف_واحد_من_موديل": "jsf.schema_types.oneof.OneOf.model",
    "جسف_ستشيما_أنواع_ينوم_JSF_ينوم": "jsf.schema_types.enum.JSFEnum",
    "جسف_ستشيما_أنواع_ينوم_JSF_ينوم_جينيرات": "jsf.schema_types.enum.JSFEnum.generate",
    "جسف_ستشيما_أنواع_ينوم_JSF_ينوم_فروم_قاموس": "jsf.schema_types.enum.JSFEnum.from_dict",
    "جسف_ستشيما_أنواع_ينوم_JSF_ينوم_موديل": "jsf.schema_types.enum.JSFEnum.model",
    "جسف_كلي_مين": "jsf.cli.main",
}

JSF_CONSTS = {
    "جسف_ستشيما_أنواع_نص_PARAM_باتيرن": "jsf.schema_types.string.PARAM_PATTERN",
    "جسف_ستشيما_أنواع_نص_URI_باتيرن": "jsf.schema_types.string.URI_PATTERN",
    "جسف_ستشيما_أنواع_نص_فراجمينت": "jsf.schema_types.string.FRAGMENT",
}

IMPORT_MODULES = ['jsf', 'jsf.cli', 'jsf.parser', 'jsf.schema_types.allof', 'jsf.schema_types.anyof', 'jsf.schema_types.array', 'jsf.schema_types.base', 'jsf.schema_types.boolean', 'jsf.schema_types.enum', 'jsf.schema_types.null', 'jsf.schema_types.number', 'jsf.schema_types.object', 'jsf.schema_types.oneof', 'jsf.schema_types.string']
IMPORT_CHECK = r"(?<![\w.])(?:jsf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSF_HELP = [
    "# jsf - مكتبة jsf للغة APL",
]

_JSF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSF_CONSTS:
        return JSF_CONSTS[word]
    if word in JSF_FUNCS:
        return JSF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSF_TOKEN.sub(_jsf_replace, text)
