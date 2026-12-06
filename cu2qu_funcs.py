"""مولّد تلقائياً — مكتبة cu2qu لـ APL.

مكتبة cu2qu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cu2qu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CU2QU_FUNCS = {
    "كو_2_كو_بينس_كو_2_كو_بوينت_بين": "cu2qu.pens.Cu2QuPointPen",
    "كو_2_كو_بينس_كو_2_كو_بوينت_بين_أضف_كومبونينت": "cu2qu.pens.Cu2QuPointPen.addComponent",
    "كو_2_كو_بينس_كو_2_كو_بين": "cu2qu.pens.Cu2QuPen",
    "كو_2_كو_بينس_كو_2_كو_بين_أضف_كومبونينت": "cu2qu.pens.Cu2QuPen.addComponent",
    "كو_2_كو_بينس_كو_2_كو_بين_أغلق_مسار": "cu2qu.pens.Cu2QuPen.closePath",
    "كو_2_كو_بينس_كو_2_كو_بين_سطر_إلى": "cu2qu.pens.Cu2QuPen.lineTo",
    "كو_2_كو_بينس_كو_2_كو_بين_ق_كورف_إلى": "cu2qu.pens.Cu2QuPen.qCurveTo",
    "كو_2_كو_بينس_كو_2_كو_بين_كورف_إلى": "cu2qu.pens.Cu2QuPen.curveTo",
    "كو_2_كو_بينس_كو_2_كو_بين_موف_إلى": "cu2qu.pens.Cu2QuPen.moveTo",
    "كو_2_كو_بينس_كو_2_كو_بين_نهاية_مسار": "cu2qu.pens.Cu2QuPen.endPath",
    "كو_2_كو_سيثون_اتحاد": "cu2qu.cython.union",
    "كو_2_كو_سيثون_اتحاد_نوع": "cu2qu.cython.UnionType",
    "كو_2_كو_سيثون_ادريس": "cu2qu.cython.address",
    "كو_2_كو_سيثون_اري": "cu2qu.cython.array",
    "كو_2_كو_سيثون_اري_نوع": "cu2qu.cython.ArrayType",
    "كو_2_كو_سيثون_بوينتير": "cu2qu.cython.pointer",
    "كو_2_كو_سيثون_بوينتير_نوع": "cu2qu.cython.PointerType",
    "كو_2_كو_سيثون_تيبيديف": "cu2qu.cython.typedef",
    "كو_2_كو_سيثون_تيبيوف": "cu2qu.cython.typeof",
    "كو_2_كو_سيثون_تيست_اسيرت_مسار_يكسيستس": "cu2qu.cython.test_assert_path_exists",
    "كو_2_كو_سيثون_تيست_فيل_يف_مسار_يكسيستس": "cu2qu.cython.test_fail_if_path_exists",
    "كو_2_كو_سيثون_ديكلار": "cu2qu.cython.declare",
    "كو_2_كو_سيثون_ستروكت": "cu2qu.cython.struct",
    "كو_2_كو_سيثون_ستروكت_نوع": "cu2qu.cython.StructType",
    "كو_2_كو_سيثون_سيثون_دوت_باراليل": "cu2qu.cython.CythonDotParallel",
    "كو_2_كو_سيثون_سيثون_دوت_باراليل_باراليل": "cu2qu.cython.CythonDotParallel.parallel",
    "كو_2_كو_سيثون_سيثون_دوت_باراليل_برانج": "cu2qu.cython.CythonDotParallel.prange",
    "كو_2_كو_سيثون_سيثون_دوت_باراليل_ثريديد": "cu2qu.cython.CythonDotParallel.threadid",
    "كو_2_كو_سيثون_سيثون_ميتا_نوع": "cu2qu.cython.CythonMetaType",
    "كو_2_كو_سيثون_سيثون_نوع": "cu2qu.cython.CythonType",
    "كو_2_كو_سيثون_سيثون_نوع_وبجيكت": "cu2qu.cython.CythonTypeObject",
    "كو_2_كو_سيثون_سيزيوف": "cu2qu.cython.sizeof",
    "كو_2_كو_سيثون_فهرس_نوع": "cu2qu.cython.index_type",
    "كو_2_كو_سيثون_فوسيد_نوع": "cu2qu.cython.fused_type",
    "كو_2_كو_سيثون_كاست": "cu2qu.cython.cast",
    "كو_2_كو_سيثون_كديف": "cu2qu.cython.cdiv",
    "كو_2_كو_سيثون_كمود": "cu2qu.cython.cmod",
    "كو_2_كو_سيثون_كومبيل": "cu2qu.cython.compile",
    "كو_2_كو_سيثون_لوكالس": "cu2qu.cython.locals",
    "كو_2_كو_سيثون_ينلين": "cu2qu.cython.inline",
    "كو_2_كو_وفو_اضمم": "cu2qu.ufo.zip",
    "كو_2_كو_وفو_جلب_سيجمينتس_بين": "cu2qu.ufo.GetSegmentsPen",
    "كو_2_كو_وفو_جلب_سيجمينتس_بين_أضف_كومبونينت": "cu2qu.ufo.GetSegmentsPen.addComponent",
    "كو_2_كو_وفو_جلب_سيجمينتس_بين_أغلق_مسار": "cu2qu.ufo.GetSegmentsPen.closePath",
    "كو_2_كو_وفو_جلب_سيجمينتس_بين_سطر_إلى": "cu2qu.ufo.GetSegmentsPen.lineTo",
    "كو_2_كو_وفو_جلب_سيجمينتس_بين_ق_كورف_إلى": "cu2qu.ufo.GetSegmentsPen.qCurveTo",
    "كو_2_كو_وفو_جلب_سيجمينتس_بين_كورف_إلى": "cu2qu.ufo.GetSegmentsPen.curveTo",
    "كو_2_كو_وفو_جلب_سيجمينتس_بين_موف_إلى": "cu2qu.ufo.GetSegmentsPen.moveTo",
    "كو_2_كو_وفو_جلب_سيجمينتس_بين_نهاية_مسار": "cu2qu.ufo.GetSegmentsPen.endPath",
    "كو_2_كو_وفو_جليف_إلى_كوادراتيك": "cu2qu.ufo.glyph_to_quadratic",
    "كو_2_كو_وفو_جليفس_إلى_كوادراتيك": "cu2qu.ufo.glyphs_to_quadratic",
    "كو_2_كو_وفو_فونت_إلى_كوادراتيك": "cu2qu.ufo.font_to_quadratic",
    "كو_2_كو_وفو_فونتس_إلى_كوادراتيك": "cu2qu.ufo.fonts_to_quadratic",
    "كو_2_كو_يرورس_ابروكس_نوت_فاوند_خطأ": "cu2qu.errors.ApproxNotFoundError",
    "كو_2_كو_يرورس_خطأ": "cu2qu.errors.Error",
    "كو_2_كو_يرورس_ونيكوال_اضمم_لينجثس_خطأ": "cu2qu.errors.UnequalZipLengthsError",
    "كو_2_كو_يرورس_ينكومباتيبل_جليفس_خطأ": "cu2qu.errors.IncompatibleGlyphsError",
    "كو_2_كو_يرورس_ينكومباتيبل_سيجمينت_أنواع_خطأ": "cu2qu.errors.IncompatibleSegmentTypesError",
    "كو_2_كو_يرورس_ينكومباتيبل_سيجمينت_رقم_خطأ": "cu2qu.errors.IncompatibleSegmentNumberError",
    "كو_2_كو_يرورس_ينكومباتيبل_فونتس_خطأ": "cu2qu.errors.IncompatibleFontsError",
}

CU2QU_CONSTS = {
    "كو_2_كو_كو_2_كو_MAX_N": "cu2qu.cu2qu.MAX_N",
    "كو_2_كو_كو_2_كو_NAN": "cu2qu.cu2qu.NAN",
    "كو_2_كو_كو_2_كو_كومبيليد": "cu2qu.cu2qu.COMPILED",
    "كو_2_كو_وفو_CURVE_TYPE_LIB_KEY": "cu2qu.ufo.CURVE_TYPE_LIB_KEY",
    "كو_2_كو_وفو_افتراضي_MAX_ERR": "cu2qu.ufo.DEFAULT_MAX_ERR",
}

IMPORT_MODULES = ['cu2qu', 'cu2qu.cu2qu', 'cu2qu.cython', 'cu2qu.errors', 'cu2qu.pens', 'cu2qu.ufo']
IMPORT_CHECK = r"(?<![\w.])(?:cu2qu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CU2QU_HELP = [
    "# cu2qu - مكتبة cu2qu للغة APL",
]

_CU2QU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cu2qu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CU2QU_CONSTS:
        return CU2QU_CONSTS[word]
    if word in CU2QU_FUNCS:
        return CU2QU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CU2QU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CU2QU_TOKEN.sub(_cu2qu_replace, text)
