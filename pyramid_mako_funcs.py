"""مولّد تلقائياً — مكتبة pyramid_mako لـ APL.

مكتبة pyramid_mako للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyramid_mako، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRAMID_MAKO_FUNCS = {
    "بيراميد_ماكو_أضف_ماكو_رينديرير": "pyramid_mako.add_mako_renderer",
    "بيراميد_ماكو_بارس_خيارات_فروم_سيتينجس": "pyramid_mako.parse_options_from_settings",
    "بيراميد_ماكو_بكج_ريساورك_تيمبلات_لوكوب": "pyramid_mako.PkgResourceTemplateLookup",
    "بيراميد_ماكو_بكج_ريساورك_تيمبلات_لوكوب_ادجوست_وري": "pyramid_mako.PkgResourceTemplateLookup.adjust_uri",
    "بيراميد_ماكو_بكج_ريساورك_تيمبلات_لوكوب_جلب_تيمبلات": "pyramid_mako.PkgResourceTemplateLookup.get_template",
    "بيراميد_ماكو_كومبات_ريريس": "pyramid_mako.compat.reraise",
    "بيراميد_ماكو_كومبات_نص": "pyramid_mako.compat.text_",
    "بيراميد_ماكو_كومبات_هل_نونستر_تكرار": "pyramid_mako.compat.is_nonstr_iter",
    "بيراميد_ماكو_ماكو_رينديرير_فاكتوري": "pyramid_mako.MakoRendererFactory",
    "بيراميد_ماكو_ماكو_رينديرينج_استثناء": "pyramid_mako.MakoRenderingException",
    "بيراميد_ماكو_ماكو_لوكوب_تيمبلات_رينديرير": "pyramid_mako.MakoLookupTemplateRenderer",
    "بيراميد_ماكو_ينكلوديم": "pyramid_mako.includeme",
}

PYRAMID_MAKO_CONSTS = {
    "بيراميد_ماكو_كومبات_PY2": "pyramid_mako.compat.PY2",
}

IMPORT_MODULES = ['pyramid_mako', 'pyramid_mako.compat']
IMPORT_CHECK = r"(?<![\w.])(?:pyramid_mako)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRAMID_MAKO_HELP = [
    "# pyramid_mako - مكتبة pyramid_mako للغة APL",
]

_PYRAMID_MAKO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyramid_mako_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRAMID_MAKO_CONSTS:
        return PYRAMID_MAKO_CONSTS[word]
    if word in PYRAMID_MAKO_FUNCS:
        return PYRAMID_MAKO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRAMID_MAKO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRAMID_MAKO_TOKEN.sub(_pyramid_mako_replace, text)
