"""مولّد تلقائياً — مكتبة pyzaplineplus لـ APL.

مكتبة pyzaplineplus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyzaplineplus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYZAPLINEPLUS_FUNCS = {
    "بيزابلينيبلوس_كور_بي_زابلين_زائد": "pyzaplineplus.core.PyZaplinePlus",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_أضف_باك_فلات_تشانيلس": "pyzaplineplus.core.PyZaplinePlus.add_back_flat_channels",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_ابلي_زابلين_إلى_مقطع": "pyzaplineplus.core.PyZaplinePlus.apply_zapline_to_chunk",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_ادابتيف_كلينينج": "pyzaplineplus.core.PyZaplinePlus.adaptive_cleaning",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_ادابتيف_مقطع_ديتيكتيون": "pyzaplineplus.core.PyZaplinePlus.adaptive_chunk_detection",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_باندباس_صفّي": "pyzaplineplus.core.PyZaplinePlus.bandpass_filter",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_ثابت_مقطع_ديتيكتيون": "pyzaplineplus.core.PyZaplinePlus.fixed_chunk_detection",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_جينيرات_اوتبوت_فيجوريس": "pyzaplineplus.core.PyZaplinePlus.generate_output_figures",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_ديتيكت_سطر_نويس": "pyzaplineplus.core.PyZaplinePlus.detect_line_noise",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_ديتيكت_فلات_تشانيلس": "pyzaplineplus.core.PyZaplinePlus.detect_flat_channels",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_ديتيكت_مقطع_نويس": "pyzaplineplus.core.PyZaplinePlus.detect_chunk_noise",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_ديتيكت_نويس_فريكوينسيس": "pyzaplineplus.core.PyZaplinePlus.detect_noise_frequencies",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_شغّل": "pyzaplineplus.core.PyZaplinePlus.run",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_فيناليز_ينبوتس": "pyzaplineplus.core.PyZaplinePlus.finalize_inputs",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_كومبوت_اناليتيكس": "pyzaplineplus.core.PyZaplinePlus.compute_analytics",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_كومبوت_سبيكتروم": "pyzaplineplus.core.PyZaplinePlus.compute_spectrum",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_انحياز_فت": "pyzaplineplus.core.PyZaplinePlus.nt_bias_fft",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_بكا": "pyzaplineplus.core.PyZaplinePlus.nt_pca",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_بكاروت": "pyzaplineplus.core.PyZaplinePlus.nt_pcarot",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_تسر": "pyzaplineplus.core.PyZaplinePlus.nt_tsr",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_دس_0": "pyzaplineplus.core.PyZaplinePlus.nt_dss0",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_ديمين": "pyzaplineplus.core.PyZaplinePlus.nt_demean",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_ريجكوف": "pyzaplineplus.core.PyZaplinePlus.nt_regcov",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_سبيكت_بلوت": "pyzaplineplus.core.PyZaplinePlus.nt_spect_plot",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_سموث": "pyzaplineplus.core.PyZaplinePlus.nt_smooth",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_فولد": "pyzaplineplus.core.PyZaplinePlus.nt_fold",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_فيكمولت": "pyzaplineplus.core.PyZaplinePlus.nt_vecmult",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_كسكوف": "pyzaplineplus.core.PyZaplinePlus.nt_xcov",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_كوف": "pyzaplineplus.core.PyZaplinePlus.nt_cov",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_مات": "pyzaplineplus.core.PyZaplinePlus.nt_mmat",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_مات_0": "pyzaplineplus.core.PyZaplinePlus.nt_mmat0",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_مولتيشيفت": "pyzaplineplus.core.PyZaplinePlus.nt_multishift",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_نورمكول": "pyzaplineplus.core.PyZaplinePlus.nt_normcol",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نت_ونفولد": "pyzaplineplus.core.PyZaplinePlus.nt_unfold",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_نورماليز_توبكس": "pyzaplineplus.core.PyZaplinePlus.normalize_topcs",
    "بيزابلينيبلوس_كور_بي_زابلين_زائد_يتيراتيف_اوتلير_ريموفال": "pyzaplineplus.core.PyZaplinePlus.iterative_outlier_removal",
    "بيزابلينيبلوس_كور_زابلين_زائد": "pyzaplineplus.core.zapline_plus",
    "بيزابلينيبلوس_نويس_ديتيكتيون_جد_التالي_نويسيفريق": "pyzaplineplus.noise_detection.find_next_noisefreq",
}

PYZAPLINEPLUS_CONSTS = {
}

IMPORT_MODULES = ['pyzaplineplus', 'pyzaplineplus.core', 'pyzaplineplus.noise_detection']
IMPORT_CHECK = r"(?<![\w.])(?:pyzaplineplus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYZAPLINEPLUS_HELP = [
    "# pyzaplineplus - مكتبة pyzaplineplus للغة APL",
]

_PYZAPLINEPLUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyzaplineplus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYZAPLINEPLUS_CONSTS:
        return PYZAPLINEPLUS_CONSTS[word]
    if word in PYZAPLINEPLUS_FUNCS:
        return PYZAPLINEPLUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYZAPLINEPLUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYZAPLINEPLUS_TOKEN.sub(_pyzaplineplus_replace, text)
