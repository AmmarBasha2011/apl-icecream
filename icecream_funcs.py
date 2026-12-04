"""مولّد تلقائياً — مكتبة icecream لـ APL.

مكتبة icecream للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icecream، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICECREAM_FUNCS = {
    "يسيكريم_بويلتينس_ونينستال": "icecream.builtins.uninstall",
    "يسيكريم_بويلتينس_ينستال": "icecream.builtins.install",
    "يسيكريم_كولورينج_سولاريزيد_دارك": "icecream.coloring.SolarizedDark",
    "يسيكريم_يسيكريم_ارجومينت_إلى_نص": "icecream.icecream.argumentToString",
    "يسيكريم_يسيكريم_استدعاء_ور_قيمة": "icecream.icecream.call_or_value",
    "يسيكريم_يسيكريم_بريفيكس_أسطر": "icecream.icecream.prefix_lines",
    "يسيكريم_يسيكريم_بريفيكس_أول_سطر_يندينت_ريمينينج": "icecream.icecream.prefix_first_line_indent_remaining",
    "يسيكريم_يسيكريم_بيند_ستاتيك_فاريابل": "icecream.icecream.bindStaticVariable",
    "يسيكريم_يسيكريم_تيمير": "icecream.icecream.Timer",
    "يسيكريم_يسيكريم_تيمير_فورمات_دوراتيون": "icecream.icecream.Timer.format_duration",
    "يسيكريم_يسيكريم_ساف_بفورمات": "icecream.icecream.safe_pformat",
    "يسيكريم_يسيكريم_ساورك": "icecream.icecream.Source",
    "يسيكريم_يسيكريم_ساورك_جلب_نص_ويث_يندينتاتيون": "icecream.icecream.Source.get_text_with_indentation",
    "يسيكريم_يسيكريم_ستداوت_برينت": "icecream.icecream.stdout_print",
    "يسيكريم_يسيكريم_ستدير_برينت": "icecream.icecream.stderr_print",
    "يسيكريم_يسيكريم_سوبورت_تيرمينال_كولورس_ين_نوافذ": "icecream.icecream.supportTerminalColorsInWindows",
    "يسيكريم_يسيكريم_سينتينيل": "icecream.icecream.Sentinel",
    "يسيكريم_يسيكريم_سينجليديسباتش": "icecream.icecream.singledispatch",
    "يسيكريم_يسيكريم_فورمات_زوج": "icecream.icecream.formatPair",
    "يسيكريم_يسيكريم_كولوريز": "icecream.icecream.colorize",
    "يسيكريم_يسيكريم_كولوريزيد_ستداوت_برينت": "icecream.icecream.colorizedStdoutPrint",
    "يسيكريم_يسيكريم_كولوريزيد_ستدير_برينت": "icecream.icecream.colorizedStderrPrint",
    "يسيكريم_يسيكريم_هل_ليتيرال": "icecream.icecream.isLiteral",
    "يسيكريم_يسيكريم_يك_كريم_ديبوجير": "icecream.icecream.IceCreamDebugger",
    "يسيكريم_يسيكريم_يك_كريم_ديبوجير_ديسابل": "icecream.icecream.IceCreamDebugger.disable",
    "يسيكريم_يسيكريم_يك_كريم_ديبوجير_فورمات": "icecream.icecream.IceCreamDebugger.format",
    "يسيكريم_يسيكريم_يك_كريم_ديبوجير_كونفيجور_اوتبوت": "icecream.icecream.IceCreamDebugger.configureOutput",
    "يسيكريم_يسيكريم_يك_كريم_ديبوجير_وس_ستداوت": "icecream.icecream.IceCreamDebugger.use_stdout",
    "يسيكريم_يسيكريم_يك_كريم_ديبوجير_وس_ستدير": "icecream.icecream.IceCreamDebugger.use_stderr",
    "يسيكريم_يسيكريم_يك_كريم_ديبوجير_ينابل": "icecream.icecream.IceCreamDebugger.enable",
    "يسيكريم_يسيكريم_يملك_نون_اسي_تشارس": "icecream.icecream.has_non_ascii_chars",
}

ICECREAM_CONSTS = {
    "يسيكريم_كولورينج_سولاريزيد_دارك_BASE0": "icecream.coloring.SolarizedDark.BASE0",
    "يسيكريم_كولورينج_سولاريزيد_دارك_BASE1": "icecream.coloring.SolarizedDark.BASE1",
    "يسيكريم_كولورينج_سولاريزيد_دارك_BASE2": "icecream.coloring.SolarizedDark.BASE2",
    "يسيكريم_كولورينج_سولاريزيد_دارك_BASE3": "icecream.coloring.SolarizedDark.BASE3",
    "يسيكريم_كولورينج_سولاريزيد_دارك_BLUE": "icecream.coloring.SolarizedDark.BLUE",
    "يسيكريم_كولورينج_سولاريزيد_دارك_CYAN": "icecream.coloring.SolarizedDark.CYAN",
    "يسيكريم_كولورينج_سولاريزيد_دارك_GREEN": "icecream.coloring.SolarizedDark.GREEN",
    "يسيكريم_كولورينج_سولاريزيد_دارك_RED": "icecream.coloring.SolarizedDark.RED",
    "يسيكريم_كولورينج_سولاريزيد_دارك_باسي0": "icecream.coloring.SolarizedDark.BASE00",
    "يسيكريم_كولورينج_سولاريزيد_دارك_باسي01": "icecream.coloring.SolarizedDark.BASE01",
    "يسيكريم_كولورينج_سولاريزيد_دارك_باسي02": "icecream.coloring.SolarizedDark.BASE02",
    "يسيكريم_كولورينج_سولاريزيد_دارك_باسي03": "icecream.coloring.SolarizedDark.BASE03",
    "يسيكريم_كولورينج_سولاريزيد_دارك_فيوليت": "icecream.coloring.SolarizedDark.VIOLET",
    "يسيكريم_كولورينج_سولاريزيد_دارك_ماجينتا": "icecream.coloring.SolarizedDark.MAGENTA",
    "يسيكريم_كولورينج_سولاريزيد_دارك_ورانج": "icecream.coloring.SolarizedDark.ORANGE",
    "يسيكريم_كولورينج_سولاريزيد_دارك_يلو": "icecream.coloring.SolarizedDark.YELLOW",
    "يسيكريم_يسيكريم_NO_ساورك_افيلابل_وارنينج_ميساج": "icecream.icecream.NO_SOURCE_AVAILABLE_WARNING_MESSAGE",
    "يسيكريم_يسيكريم_افتراضي_LINE_WRAP_WIDTH": "icecream.icecream.DEFAULT_LINE_WRAP_WIDTH",
    "يسيكريم_يسيكريم_افتراضي_بريفيكس": "icecream.icecream.DEFAULT_PREFIX",
    "يسيكريم_يسيكريم_افتراضي_كونتيكست_ديليميتير": "icecream.icecream.DEFAULT_CONTEXT_DELIMITER",
}

IMPORT_MODULES = ['icecream', 'icecream.__version__', 'icecream.builtins', 'icecream.coloring', 'icecream.icecream']
IMPORT_CHECK = r"(?<![\w.])(?:icecream)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICECREAM_HELP = [
    "# icecream - مكتبة icecream للغة APL",
]

_ICECREAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icecream_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICECREAM_CONSTS:
        return ICECREAM_CONSTS[word]
    if word in ICECREAM_FUNCS:
        return ICECREAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICECREAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICECREAM_TOKEN.sub(_icecream_replace, text)
