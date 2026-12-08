"""مولّد تلقائياً — مكتبة pushover_ml لـ APL.

مكتبة pushover_ml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pushover_ml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PUSHOVER_ML_FUNCS = {
    "بوشوفير_مل_GUI_افتح_جوي": "pushover_ml.GUI.open_gui",
    "بوشوفير_مل_هيلبيرس_SCWB_ريكويريمينت_ديم_ريفويرزو": "pushover_ml.Helpers.SCWB_requirement.DimRefuerzo",
    "بوشوفير_مل_هيلبيرس_SCWB_ريكويريمينت_كومبروباسيون_نورما": "pushover_ml.Helpers.SCWB_requirement.comprobacion_norma",
    "بوشوفير_مل_هيلبيرس_SCWB_ريكويريمينت_ينتيراكتيون_دياجرام_ك_N": "pushover_ml.Helpers.SCWB_requirement.interaction_diagram_kN",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_مولتيبل_كومبروباسيون_رانجوس": "pushover_ml.Helpers.Requirements_Multiple.comprobacion_rangos",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_مولتيبل_كومبروباسيون_ستروكتور": "pushover_ml.Helpers.Requirements_Multiple.comprobacion_structure",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_مولتيبل_كومبروباسيون_فورماتو": "pushover_ml.Helpers.Requirements_Multiple.comprobacion_formato",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_مولتيبل_كومبروباسيون_كومبليتو_مولتيبل": "pushover_ml.Helpers.Requirements_Multiple.comprobacion_completo_multiple",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_مولتيبل_كومبروباسيون_نورما_جينيرال": "pushover_ml.Helpers.Requirements_Multiple.comprobacion_norma_general",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_ينديفيدوال_كومبروباسيون_رانجوس": "pushover_ml.Helpers.Requirements_Individual.comprobacion_rangos",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_ينديفيدوال_كومبروباسيون_فورماتو": "pushover_ml.Helpers.Requirements_Individual.comprobacion_formato",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_ينديفيدوال_كومبروباسيون_كومبليتو_ينديفيدوال": "pushover_ml.Helpers.Requirements_Individual.comprobacion_completo_individual",
    "بوشوفير_مل_هيلبيرس_ريكويريمينتس_ينديفيدوال_كومبروباسيون_نورما_جينيرال": "pushover_ml.Helpers.Requirements_Individual.comprobacion_norma_general",
}

PUSHOVER_ML_CONSTS = {
}

IMPORT_MODULES = ['pushover_ml', 'pushover_ml.GUI', 'pushover_ml.Helpers.Requirements_Individual', 'pushover_ml.Helpers.Requirements_Multiple', 'pushover_ml.Helpers.SCWB_requirement']
IMPORT_CHECK = r"(?<![\w.])(?:pushover_ml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PUSHOVER_ML_HELP = [
    "# pushover_ml - مكتبة pushover_ml للغة APL",
]

_PUSHOVER_ML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pushover_ml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PUSHOVER_ML_CONSTS:
        return PUSHOVER_ML_CONSTS[word]
    if word in PUSHOVER_ML_FUNCS:
        return PUSHOVER_ML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PUSHOVER_ML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PUSHOVER_ML_TOKEN.sub(_pushover_ml_replace, text)
