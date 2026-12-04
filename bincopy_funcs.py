"""مولّد تلقائياً — مكتبة bincopy لـ APL.

مكتبة bincopy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bincopy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BINCOPY_FUNCS = {
    "بينكوبي_أضف_بيانات_خطأ": "bincopy.AddDataError",
    "بينكوبي_باك_سريك": "bincopy.pack_srec",
    "بينكوبي_باك_يهيكس": "bincopy.pack_ihex",
    "بينكوبي_بريتي_تي_تكست": "bincopy.pretty_ti_txt",
    "بينكوبي_بريتي_سريك": "bincopy.pretty_srec",
    "بينكوبي_بريتي_يهيكس": "bincopy.pretty_ihex",
    "بينكوبي_بين_ملف": "bincopy.BinFile",
    "بينكوبي_بين_ملف_أضف": "bincopy.BinFile.add",
    "بينكوبي_بين_ملف_أضف_بيناري": "bincopy.BinFile.add_binary",
    "بينكوبي_بين_ملف_أضف_بيناري_ملف": "bincopy.BinFile.add_binary_file",
    "بينكوبي_بين_ملف_أضف_تي_تكست": "bincopy.BinFile.add_ti_txt",
    "بينكوبي_بين_ملف_أضف_تي_تكست_ملف": "bincopy.BinFile.add_ti_txt_file",
    "بينكوبي_بين_ملف_أضف_سريك": "bincopy.BinFile.add_srec",
    "بينكوبي_بين_ملف_أضف_سريك_ملف": "bincopy.BinFile.add_srec_file",
    "بينكوبي_بين_ملف_أضف_فيريلوج_فميم": "bincopy.BinFile.add_verilog_vmem",
    "بينكوبي_بين_ملف_أضف_فيريلوج_فميم_ملف": "bincopy.BinFile.add_verilog_vmem_file",
    "بينكوبي_بين_ملف_أضف_ملف": "bincopy.BinFile.add_file",
    "بينكوبي_بين_ملف_أضف_ميكروتشيب_هيكس": "bincopy.BinFile.add_microchip_hex",
    "بينكوبي_بين_ملف_أضف_ميكروتشيب_هيكس_ملف": "bincopy.BinFile.add_microchip_hex_file",
    "بينكوبي_بين_ملف_أضف_يلف": "bincopy.BinFile.add_elf",
    "بينكوبي_بين_ملف_أضف_يلف_ملف": "bincopy.BinFile.add_elf_file",
    "بينكوبي_بين_ملف_أضف_يهيكس": "bincopy.BinFile.add_ihex",
    "بينكوبي_بين_ملف_أضف_يهيكس_ملف": "bincopy.BinFile.add_ihex_file",
    "بينكوبي_بين_ملف_اس_اري": "bincopy.BinFile.as_array",
    "بينكوبي_بين_ملف_اس_بيناري": "bincopy.BinFile.as_binary",
    "بينكوبي_بين_ملف_اس_تي_تكست": "bincopy.BinFile.as_ti_txt",
    "بينكوبي_بين_ملف_اس_سريك": "bincopy.BinFile.as_srec",
    "بينكوبي_بين_ملف_اس_فيريلوج_فميم": "bincopy.BinFile.as_verilog_vmem",
    "بينكوبي_بين_ملف_اس_ميكروتشيب_هيكس": "bincopy.BinFile.as_microchip_hex",
    "بينكوبي_بين_ملف_اس_هيكسدومب": "bincopy.BinFile.as_hexdump",
    "بينكوبي_بين_ملف_اس_يهيكس": "bincopy.BinFile.as_ihex",
    "بينكوبي_بين_ملف_استثناء": "bincopy.BinFile.exclude",
    "بينكوبي_بين_ملف_فيل": "bincopy.BinFile.fill",
    "بينكوبي_بين_ملف_كروب": "bincopy.BinFile.crop",
    "بينكوبي_بين_ملف_لياوت": "bincopy.BinFile.layout",
    "بينكوبي_بين_ملف_معلومات": "bincopy.BinFile.info",
    "بينكوبي_خطأ": "bincopy.Error",
    "بينكوبي_سيجمينت": "bincopy.Segment",
    "بينكوبي_سيجمينت_أضف_بيانات": "bincopy.Segment.add_data",
    "بينكوبي_سيجمينت_احذف_بيانات": "bincopy.Segment.remove_data",
    "بينكوبي_سيجمينت_تشونكس": "bincopy.Segment.chunks",
    "بينكوبي_سيجمينتس": "bincopy.Segments",
    "بينكوبي_سيجمينتس_أضف": "bincopy.Segments.add",
    "بينكوبي_سيجمينتس_احذف": "bincopy.Segments.remove",
    "بينكوبي_سيجمينتس_تشونكس": "bincopy.Segments.chunks",
    "بينكوبي_كرك_سريك": "bincopy.crc_srec",
    "بينكوبي_كرك_يهيكس": "bincopy.crc_ihex",
    "بينكوبي_كومينت_ريموفير": "bincopy.comment_remover",
    "بينكوبي_هل_تي_تكست": "bincopy.is_ti_txt",
    "بينكوبي_هل_سريك": "bincopy.is_srec",
    "بينكوبي_هل_فيريلوج_فميم": "bincopy.is_verilog_vmem",
    "بينكوبي_هل_يهيكس": "bincopy.is_ihex",
    "بينكوبي_ونباك_سريك": "bincopy.unpack_srec",
    "بينكوبي_ونباك_يهيكس": "bincopy.unpack_ihex",
    "بينكوبي_ونسوبورتيد_ملف_فورمات_خطأ": "bincopy.UnsupportedFileFormatError",
}

BINCOPY_CONSTS = {
    "بينكوبي_IHEX_DATA": "bincopy.IHEX_DATA",
    "بينكوبي_IHEX_END_OF_FILE": "bincopy.IHEX_END_OF_FILE",
    "بينكوبي_IHEX_START_سيجمينت_ادريس": "bincopy.IHEX_START_SEGMENT_ADDRESS",
    "بينكوبي_IHEX_START_لينير_ادريس": "bincopy.IHEX_START_LINEAR_ADDRESS",
    "بينكوبي_IHEX_يكستينديد_سيجمينت_ادريس": "bincopy.IHEX_EXTENDED_SEGMENT_ADDRESS",
    "بينكوبي_IHEX_يكستينديد_لينير_ادريس": "bincopy.IHEX_EXTENDED_LINEAR_ADDRESS",
    "بينكوبي_TI_TXT_BYTES_PER_LINE": "bincopy.TI_TXT_BYTES_PER_LINE",
    "بينكوبي_افتراضي_WORD_SIZE_BITS": "bincopy.DEFAULT_WORD_SIZE_BITS",
}

IMPORT_MODULES = ['bincopy']
IMPORT_CHECK = r"(?<![\w.])(?:bincopy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BINCOPY_HELP = [
    "# bincopy - مكتبة bincopy للغة APL",
]

_BINCOPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bincopy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BINCOPY_CONSTS:
        return BINCOPY_CONSTS[word]
    if word in BINCOPY_FUNCS:
        return BINCOPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BINCOPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BINCOPY_TOKEN.sub(_bincopy_replace, text)
