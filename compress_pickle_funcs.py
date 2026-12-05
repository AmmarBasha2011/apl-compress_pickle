"""مولّد تلقائياً — مكتبة compress_pickle لـ APL.

مكتبة compress_pickle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية compress_pickle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMPRESS_PICKLE_FUNCS = {
    "كومبريس_بيكل_بيكليرس_أساس_أساس_بيكلير_IO": "compress_pickle.picklers.base.BasePicklerIO",
    "كومبريس_بيكل_بيكليرس_أساس_أساس_بيكلير_IO_حمّل": "compress_pickle.picklers.base.BasePicklerIO.load",
    "كومبريس_بيكل_بيكليرس_أساس_أساس_بيكلير_IO_فرّغ": "compress_pickle.picklers.base.BasePicklerIO.dump",
    "كومبريس_بيكل_بيكليرس_بيكل_بويلتين_بيكلير_IO": "compress_pickle.picklers.pickle.BuiltinPicklerIO",
    "كومبريس_بيكل_بيكليرس_بيكل_بويلتين_بيكلير_IO_حمّل": "compress_pickle.picklers.pickle.BuiltinPicklerIO.load",
    "كومبريس_بيكل_بيكليرس_بيكل_بويلتين_بيكلير_IO_فرّغ": "compress_pickle.picklers.pickle.BuiltinPicklerIO.dump",
    "كومبريس_بيكل_بيكليرس_ديل_ديل_بيكلير_IO": "compress_pickle.picklers.dill.DillPicklerIO",
    "كومبريس_بيكل_بيكليرس_ديل_ديل_بيكلير_IO_حمّل": "compress_pickle.picklers.dill.DillPicklerIO.load",
    "كومبريس_بيكل_بيكليرس_ديل_ديل_بيكلير_IO_فرّغ": "compress_pickle.picklers.dill.DillPicklerIO.dump",
    "كومبريس_بيكل_بيكليرس_ريجيستري_جلب_كنون_بيكليرس": "compress_pickle.picklers.registry.get_known_picklers",
    "كومبريس_بيكل_بيكليرس_ريجيستري_قائمة_ريجيستيريد_بيكليرس": "compress_pickle.picklers.registry.list_registered_picklers",
    "كومبريس_بيكل_بيكليرس_كلاودبيكل_كلاود_بيكلير_IO": "compress_pickle.picklers.cloudpickle.CloudPicklerIO",
    "كومبريس_بيكل_بيكليرس_كلاودبيكل_كلاود_بيكلير_IO_حمّل": "compress_pickle.picklers.cloudpickle.CloudPicklerIO.load",
    "كومبريس_بيكل_بيكليرس_كلاودبيكل_كلاود_بيكلير_IO_فرّغ": "compress_pickle.picklers.cloudpickle.CloudPicklerIO.dump",
    "كومبريس_بيكل_بيكليرس_مارشال_مارشال_بيكلير_IO": "compress_pickle.picklers.marshal.MarshalPicklerIO",
    "كومبريس_بيكل_بيكليرس_مارشال_مارشال_بيكلير_IO_حمّل": "compress_pickle.picklers.marshal.MarshalPicklerIO.load",
    "كومبريس_بيكل_بيكليرس_مارشال_مارشال_بيكلير_IO_فرّغ": "compress_pickle.picklers.marshal.MarshalPicklerIO.dump",
    "كومبريس_بيكل_بيكليرس_وبتيميزيد_بيكل_وبتيميزيد_بيكلير_IO": "compress_pickle.picklers.optimized_pickle.OptimizedPicklerIO",
    "كومبريس_بيكل_بيكليرس_وبتيميزيد_بيكل_وبتيميزيد_بيكلير_IO_فرّغ": "compress_pickle.picklers.optimized_pickle.OptimizedPicklerIO.dump",
    "كومبريس_بيكل_كومبريس_بيكل_حمّل": "compress_pickle.compress_pickle.load",
    "كومبريس_بيكل_كومبريس_بيكل_دومبس": "compress_pickle.compress_pickle.dumps",
    "كومبريس_بيكل_كومبريس_بيكل_فرّغ": "compress_pickle.compress_pickle.dump",
    "كومبريس_بيكل_كومبريس_بيكل_لودس": "compress_pickle.compress_pickle.loads",
    "كومبريس_بيكل_كومبريسيرس_أساس_أساس_كومبريسير": "compress_pickle.compressers.base.BaseCompresser",
    "كومبريس_بيكل_كومبريسيرس_أساس_أساس_كومبريسير_أغلق": "compress_pickle.compressers.base.BaseCompresser.close",
    "كومبريس_بيكل_كومبريسيرس_أساس_أساس_كومبريسير_جلب_تدفق": "compress_pickle.compressers.base.BaseCompresser.get_stream",
    "كومبريس_بيكل_كومبريسيرس_بز_2_بز_2_كومبريسير": "compress_pickle.compressers.bz2.Bz2Compresser",
    "كومبريس_بيكل_كومبريسيرس_بز_2_بز_2_كومبريسير_أغلق": "compress_pickle.compressers.bz2.Bz2Compresser.close",
    "كومبريس_بيكل_كومبريسيرس_بز_2_بز_2_كومبريسير_جلب_تدفق": "compress_pickle.compressers.bz2.Bz2Compresser.get_stream",
    "كومبريس_بيكل_كومبريسيرس_جزيب_جزيب_كومبريسير": "compress_pickle.compressers.gzip.GzipCompresser",
    "كومبريس_بيكل_كومبريسيرس_جزيب_جزيب_كومبريسير_أغلق": "compress_pickle.compressers.gzip.GzipCompresser.close",
    "كومبريس_بيكل_كومبريسيرس_جزيب_جزيب_كومبريسير_جلب_تدفق": "compress_pickle.compressers.gzip.GzipCompresser.get_stream",
    "كومبريس_بيكل_كومبريسيرس_ريجيستري_جلب_افتراضي_كومبريسيون_مابينج": "compress_pickle.compressers.registry.get_default_compression_mapping",
    "كومبريس_بيكل_كومبريسيرس_ريجيستري_جلب_ريجيستيريد_يكستينسيونس": "compress_pickle.compressers.registry.get_registered_extensions",
    "كومبريس_بيكل_كومبريسيرس_ريجيستري_جلب_كنون_كومبريسيونس": "compress_pickle.compressers.registry.get_known_compressions",
    "كومبريس_بيكل_كومبريسيرس_ريجيستري_فاليدات_كومبريسيون": "compress_pickle.compressers.registry.validate_compression",
    "كومبريس_بيكل_كومبريسيرس_ريجيستري_قائمة_ريجيستيريد_كومبريسيرس": "compress_pickle.compressers.registry.list_registered_compressers",
    "كومبريس_بيكل_كومبريسيرس_زيبفيل_زيبفيل_كومبريسير": "compress_pickle.compressers.zipfile.ZipfileCompresser",
    "كومبريس_بيكل_كومبريسيرس_زيبفيل_زيبفيل_كومبريسير_أغلق": "compress_pickle.compressers.zipfile.ZipfileCompresser.close",
    "كومبريس_بيكل_كومبريسيرس_زيبفيل_زيبفيل_كومبريسير_جلب_تدفق": "compress_pickle.compressers.zipfile.ZipfileCompresser.get_stream",
    "كومبريس_بيكل_كومبريسيرس_لز_4_لز_4_كومبريسير": "compress_pickle.compressers.lz4.Lz4Compresser",
    "كومبريس_بيكل_كومبريسيرس_لز_4_لز_4_كومبريسير_أغلق": "compress_pickle.compressers.lz4.Lz4Compresser.close",
    "كومبريس_بيكل_كومبريسيرس_لز_4_لز_4_كومبريسير_جلب_تدفق": "compress_pickle.compressers.lz4.Lz4Compresser.get_stream",
    "كومبريس_بيكل_كومبريسيرس_لزما_لزما_كومبريسير": "compress_pickle.compressers.lzma.LzmaCompresser",
    "كومبريس_بيكل_كومبريسيرس_لزما_لزما_كومبريسير_أغلق": "compress_pickle.compressers.lzma.LzmaCompresser.close",
    "كومبريس_بيكل_كومبريسيرس_لزما_لزما_كومبريسير_جلب_تدفق": "compress_pickle.compressers.lzma.LzmaCompresser.get_stream",
    "كومبريس_بيكل_كومبريسيرس_نو_كومبريسيون_نو_كومبريسير": "compress_pickle.compressers.no_compression.NoCompresser",
    "كومبريس_بيكل_كومبريسيرس_نو_كومبريسيون_نو_كومبريسير_أغلق": "compress_pickle.compressers.no_compression.NoCompresser.close",
    "كومبريس_بيكل_كومبريسيرس_نو_كومبريسيون_نو_كومبريسير_جلب_تدفق": "compress_pickle.compressers.no_compression.NoCompresser.get_stream",
    "كومبريس_بيكل_وتيلس_ينستانتيات_كومبريسير": "compress_pickle.utils.instantiate_compresser",
    "كومبريس_بيكل_يو_أساس_افتراضي_كومبريس_اند_بيكل": "compress_pickle.io.base.default_compress_and_pickle",
    "كومبريس_بيكل_يو_أساس_افتراضي_ونكومبريس_اند_ونبيكل": "compress_pickle.io.base.default_uncompress_and_unpickle",
    "كومبريس_بيكل_يو_أساس_كومبريس_اند_بيكل": "compress_pickle.io.base.compress_and_pickle",
    "كومبريس_بيكل_يو_أساس_ونكومبريس_اند_ونبيكل": "compress_pickle.io.base.uncompress_and_unpickle",
}

COMPRESS_PICKLE_CONSTS = {
}

IMPORT_MODULES = ['compress_pickle', 'compress_pickle.compress_pickle', 'compress_pickle.compressers.base', 'compress_pickle.compressers.bz2', 'compress_pickle.compressers.gzip', 'compress_pickle.compressers.lz4', 'compress_pickle.compressers.lzma', 'compress_pickle.compressers.no_compression', 'compress_pickle.compressers.registry', 'compress_pickle.compressers.zipfile', 'compress_pickle.io.base', 'compress_pickle.picklers.base', 'compress_pickle.picklers.cloudpickle', 'compress_pickle.picklers.dill', 'compress_pickle.picklers.marshal', 'compress_pickle.picklers.optimized_pickle', 'compress_pickle.picklers.pickle', 'compress_pickle.picklers.registry', 'compress_pickle.utils']
IMPORT_CHECK = r"(?<![\w.])(?:compress_pickle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMPRESS_PICKLE_HELP = [
    "# compress_pickle - مكتبة compress_pickle للغة APL",
]

_COMPRESS_PICKLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _compress_pickle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMPRESS_PICKLE_CONSTS:
        return COMPRESS_PICKLE_CONSTS[word]
    if word in COMPRESS_PICKLE_FUNCS:
        return COMPRESS_PICKLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMPRESS_PICKLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMPRESS_PICKLE_TOKEN.sub(_compress_pickle_replace, text)
