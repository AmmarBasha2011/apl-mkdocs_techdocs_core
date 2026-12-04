"""مولّد تلقائياً — مكتبة mkdocs_techdocs_core لـ APL.

مكتبة techdocs_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية techdocs_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_TECHDOCS_CORE_FUNCS = {
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور": "techdocs_core.test_core.TestTechDocsCore",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_افتراضي_بيمدونكس": "techdocs_core.test_core.TestTechDocsCore.test_default_pymdownx",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_افتراضي_سيرتش": "techdocs_core.test_core.TestTechDocsCore.test_default_search",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_بيمدونكس_بلوكس": "techdocs_core.test_core.TestTechDocsCore.test_pymdownx_blocks",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_تيمبلات_رينديرس_مولتيلين_قيمة_اس_فاليد_جسون": "techdocs_core.test_core.TestTechDocsCore.test_template_renders__multiline_value_as_valid_json",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_ثيم_وفيريديس_تيتشدوكس_ميتاداتا": "techdocs_core.test_core.TestTechDocsCore.test_theme_overrides_techdocs_metadata",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_ثيم_وفيريديس_ديرس": "techdocs_core.test_core.TestTechDocsCore.test_theme_overrides_dirs",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_ثيم_وفيريديس_ريموفيد_وهين_اسم_هل_نوت_ماتيريال": "techdocs_core.test_core.TestTechDocsCore.test_theme_overrides_removed_when_name_is_not_material",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_ثيم_وفيريديس_وهين_اسم_هل_ماتيريال": "techdocs_core.test_core.TestTechDocsCore.test_theme_overrides_when_name_is_material",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_ريستريكت_سنيبيت_أساس_مسار": "techdocs_core.test_core.TestTechDocsCore.test_restrict_snippet_base_path",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_ريموفيس_تيتشدوكس_كور_بلوجين_فروم_إعداد": "techdocs_core.test_core.TestTechDocsCore.test_removes_techdocs_core_plugin_from_config",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_غ_ادمونيتيونس": "techdocs_core.test_core.TestTechDocsCore.test_gh_admonitions",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_ماتيريال_سيرتش": "techdocs_core.test_core.TestTechDocsCore.test_material_search",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_ميرج_افتراضي_إعداد_اند_وسير_إعداد": "techdocs_core.test_core.TestTechDocsCore.test_merge_default_config_and_user_config",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_تيست_وفيريد_افتراضي_إعداد_ويث_وسير_إعداد": "techdocs_core.test_core.TestTechDocsCore.test_override_default_config_with_user_config",
    "تيتشدوكس_كور_تيست_كور_تيست_تيتش_دوكس_كور_ضبط_وب": "techdocs_core.test_core.TestTechDocsCore.setUp",
    "تيتشدوكس_كور_تيست_كور_جلب_افتراضي_ثيم": "techdocs_core.test_core.get_default_theme",
    "تيتشدوكس_كور_تيست_كور_دومي_تيتش_دوكس_كور_بلوجين": "techdocs_core.test_core.DummyTechDocsCorePlugin",
    "تيتشدوكس_كور_كور_تيتش_دوكس_كور": "techdocs_core.core.TechDocsCore",
    "تيتشدوكس_كور_كور_تيتش_دوكس_كور_إعداد": "techdocs_core.core.TechDocsCoreConfig",
    "تيتشدوكس_كور_كور_تيتش_دوكس_كور_عند_إعداد": "techdocs_core.core.TechDocsCore.on_config",
}

MKDOCS_TECHDOCS_CORE_CONSTS = {
    "تيتشدوكس_كور_تيست_كور_تيتشدوكس_افتراضي_THEME": "techdocs_core.test_core.TECHDOCS_DEFAULT_THEME",
    "تيتشدوكس_كور_كور_تيتشدوكس_افتراضي_THEME": "techdocs_core.core.TECHDOCS_DEFAULT_THEME",
}

IMPORT_MODULES = ['techdocs_core', 'techdocs_core.core', 'techdocs_core.test_core']
IMPORT_CHECK = r"(?<![\w.])(?:techdocs_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_TECHDOCS_CORE_HELP = [
    "# mkdocs_techdocs_core - مكتبة techdocs_core للغة APL",
]

_MKDOCS_TECHDOCS_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_techdocs_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_TECHDOCS_CORE_CONSTS:
        return MKDOCS_TECHDOCS_CORE_CONSTS[word]
    if word in MKDOCS_TECHDOCS_CORE_FUNCS:
        return MKDOCS_TECHDOCS_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_TECHDOCS_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_TECHDOCS_CORE_TOKEN.sub(_mkdocs_techdocs_core_replace, text)
