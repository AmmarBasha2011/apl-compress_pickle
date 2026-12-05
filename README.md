# مكتبة compress_pickle للغة APL

مكتبة compress_pickle للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `compress_pickle`.

## التثبيت

```
عمار مكتبة تحميل compress_pickle
```

أو من داخل مشروعك:

```apl
استورد compress_pickle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `compress_pickle`، فلازم تكون متسطبة:

```
pip install compress-pickle
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 54، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كومبريس_بيكل_بيكليرس_أساس_أساس_بيكلير_IO` | `compress_pickle.picklers.base.BasePicklerIO` | دالة |
| `كومبريس_بيكل_بيكليرس_أساس_أساس_بيكلير_IO_حمّل` | `compress_pickle.picklers.base.BasePicklerIO.load` | دالة |
| `كومبريس_بيكل_بيكليرس_أساس_أساس_بيكلير_IO_فرّغ` | `compress_pickle.picklers.base.BasePicklerIO.dump` | دالة |
| `كومبريس_بيكل_بيكليرس_بيكل_بويلتين_بيكلير_IO` | `compress_pickle.picklers.pickle.BuiltinPicklerIO` | دالة |
| `كومبريس_بيكل_بيكليرس_بيكل_بويلتين_بيكلير_IO_حمّل` | `compress_pickle.picklers.pickle.BuiltinPicklerIO.load` | دالة |
| `كومبريس_بيكل_بيكليرس_بيكل_بويلتين_بيكلير_IO_فرّغ` | `compress_pickle.picklers.pickle.BuiltinPicklerIO.dump` | دالة |
| `كومبريس_بيكل_بيكليرس_ديل_ديل_بيكلير_IO` | `compress_pickle.picklers.dill.DillPicklerIO` | دالة |
| `كومبريس_بيكل_بيكليرس_ديل_ديل_بيكلير_IO_حمّل` | `compress_pickle.picklers.dill.DillPicklerIO.load` | دالة |
| `كومبريس_بيكل_بيكليرس_ديل_ديل_بيكلير_IO_فرّغ` | `compress_pickle.picklers.dill.DillPicklerIO.dump` | دالة |
| `كومبريس_بيكل_بيكليرس_ريجيستري_جلب_كنون_بيكليرس` | `compress_pickle.picklers.registry.get_known_picklers` | دالة |
| `كومبريس_بيكل_بيكليرس_ريجيستري_قائمة_ريجيستيريد_بيكليرس` | `compress_pickle.picklers.registry.list_registered_picklers` | دالة |
| `كومبريس_بيكل_بيكليرس_كلاودبيكل_كلاود_بيكلير_IO` | `compress_pickle.picklers.cloudpickle.CloudPicklerIO` | دالة |
| `كومبريس_بيكل_بيكليرس_كلاودبيكل_كلاود_بيكلير_IO_حمّل` | `compress_pickle.picklers.cloudpickle.CloudPicklerIO.load` | دالة |
| `كومبريس_بيكل_بيكليرس_كلاودبيكل_كلاود_بيكلير_IO_فرّغ` | `compress_pickle.picklers.cloudpickle.CloudPicklerIO.dump` | دالة |
| `كومبريس_بيكل_بيكليرس_مارشال_مارشال_بيكلير_IO` | `compress_pickle.picklers.marshal.MarshalPicklerIO` | دالة |
| `كومبريس_بيكل_بيكليرس_مارشال_مارشال_بيكلير_IO_حمّل` | `compress_pickle.picklers.marshal.MarshalPicklerIO.load` | دالة |
| `كومبريس_بيكل_بيكليرس_مارشال_مارشال_بيكلير_IO_فرّغ` | `compress_pickle.picklers.marshal.MarshalPicklerIO.dump` | دالة |
| `كومبريس_بيكل_بيكليرس_وبتيميزيد_بيكل_وبتيميزيد_بيكلير_IO` | `compress_pickle.picklers.optimized_pickle.OptimizedPicklerIO` | دالة |
| `كومبريس_بيكل_بيكليرس_وبتيميزيد_بيكل_وبتيميزيد_بيكلير_IO_فرّغ` | `compress_pickle.picklers.optimized_pickle.OptimizedPicklerIO.dump` | دالة |
| `كومبريس_بيكل_كومبريس_بيكل_حمّل` | `compress_pickle.compress_pickle.load` | دالة |
| `كومبريس_بيكل_كومبريس_بيكل_دومبس` | `compress_pickle.compress_pickle.dumps` | دالة |
| `كومبريس_بيكل_كومبريس_بيكل_فرّغ` | `compress_pickle.compress_pickle.dump` | دالة |
| `كومبريس_بيكل_كومبريس_بيكل_لودس` | `compress_pickle.compress_pickle.loads` | دالة |
| `كومبريس_بيكل_كومبريسيرس_أساس_أساس_كومبريسير` | `compress_pickle.compressers.base.BaseCompresser` | دالة |
| `كومبريس_بيكل_كومبريسيرس_أساس_أساس_كومبريسير_أغلق` | `compress_pickle.compressers.base.BaseCompresser.close` | دالة |
| `كومبريس_بيكل_كومبريسيرس_أساس_أساس_كومبريسير_جلب_تدفق` | `compress_pickle.compressers.base.BaseCompresser.get_stream` | دالة |
| `كومبريس_بيكل_كومبريسيرس_بز_2_بز_2_كومبريسير` | `compress_pickle.compressers.bz2.Bz2Compresser` | دالة |
| `كومبريس_بيكل_كومبريسيرس_بز_2_بز_2_كومبريسير_أغلق` | `compress_pickle.compressers.bz2.Bz2Compresser.close` | دالة |
| `كومبريس_بيكل_كومبريسيرس_بز_2_بز_2_كومبريسير_جلب_تدفق` | `compress_pickle.compressers.bz2.Bz2Compresser.get_stream` | دالة |
| `كومبريس_بيكل_كومبريسيرس_جزيب_جزيب_كومبريسير` | `compress_pickle.compressers.gzip.GzipCompresser` | دالة |
| `كومبريس_بيكل_كومبريسيرس_جزيب_جزيب_كومبريسير_أغلق` | `compress_pickle.compressers.gzip.GzipCompresser.close` | دالة |
| `كومبريس_بيكل_كومبريسيرس_جزيب_جزيب_كومبريسير_جلب_تدفق` | `compress_pickle.compressers.gzip.GzipCompresser.get_stream` | دالة |
| `كومبريس_بيكل_كومبريسيرس_ريجيستري_جلب_افتراضي_كومبريسيون_مابينج` | `compress_pickle.compressers.registry.get_default_compression_mapping` | دالة |
| `كومبريس_بيكل_كومبريسيرس_ريجيستري_جلب_ريجيستيريد_يكستينسيونس` | `compress_pickle.compressers.registry.get_registered_extensions` | دالة |
| `كومبريس_بيكل_كومبريسيرس_ريجيستري_جلب_كنون_كومبريسيونس` | `compress_pickle.compressers.registry.get_known_compressions` | دالة |
| `كومبريس_بيكل_كومبريسيرس_ريجيستري_فاليدات_كومبريسيون` | `compress_pickle.compressers.registry.validate_compression` | دالة |
| `كومبريس_بيكل_كومبريسيرس_ريجيستري_قائمة_ريجيستيريد_كومبريسيرس` | `compress_pickle.compressers.registry.list_registered_compressers` | دالة |
| `كومبريس_بيكل_كومبريسيرس_زيبفيل_زيبفيل_كومبريسير` | `compress_pickle.compressers.zipfile.ZipfileCompresser` | دالة |
| `كومبريس_بيكل_كومبريسيرس_زيبفيل_زيبفيل_كومبريسير_أغلق` | `compress_pickle.compressers.zipfile.ZipfileCompresser.close` | دالة |
| `كومبريس_بيكل_كومبريسيرس_زيبفيل_زيبفيل_كومبريسير_جلب_تدفق` | `compress_pickle.compressers.zipfile.ZipfileCompresser.get_stream` | دالة |
| `كومبريس_بيكل_كومبريسيرس_لز_4_لز_4_كومبريسير` | `compress_pickle.compressers.lz4.Lz4Compresser` | دالة |
| `كومبريس_بيكل_كومبريسيرس_لز_4_لز_4_كومبريسير_أغلق` | `compress_pickle.compressers.lz4.Lz4Compresser.close` | دالة |
| `كومبريس_بيكل_كومبريسيرس_لز_4_لز_4_كومبريسير_جلب_تدفق` | `compress_pickle.compressers.lz4.Lz4Compresser.get_stream` | دالة |
| `كومبريس_بيكل_كومبريسيرس_لزما_لزما_كومبريسير` | `compress_pickle.compressers.lzma.LzmaCompresser` | دالة |
| `كومبريس_بيكل_كومبريسيرس_لزما_لزما_كومبريسير_أغلق` | `compress_pickle.compressers.lzma.LzmaCompresser.close` | دالة |
| `كومبريس_بيكل_كومبريسيرس_لزما_لزما_كومبريسير_جلب_تدفق` | `compress_pickle.compressers.lzma.LzmaCompresser.get_stream` | دالة |
| `كومبريس_بيكل_كومبريسيرس_نو_كومبريسيون_نو_كومبريسير` | `compress_pickle.compressers.no_compression.NoCompresser` | دالة |
| `كومبريس_بيكل_كومبريسيرس_نو_كومبريسيون_نو_كومبريسير_أغلق` | `compress_pickle.compressers.no_compression.NoCompresser.close` | دالة |
| `كومبريس_بيكل_كومبريسيرس_نو_كومبريسيون_نو_كومبريسير_جلب_تدفق` | `compress_pickle.compressers.no_compression.NoCompresser.get_stream` | دالة |
| `كومبريس_بيكل_وتيلس_ينستانتيات_كومبريسير` | `compress_pickle.utils.instantiate_compresser` | دالة |
| `كومبريس_بيكل_يو_أساس_افتراضي_كومبريس_اند_بيكل` | `compress_pickle.io.base.default_compress_and_pickle` | دالة |
| `كومبريس_بيكل_يو_أساس_افتراضي_ونكومبريس_اند_ونبيكل` | `compress_pickle.io.base.default_uncompress_and_unpickle` | دالة |
| `كومبريس_بيكل_يو_أساس_كومبريس_اند_بيكل` | `compress_pickle.io.base.compress_and_pickle` | دالة |
| `كومبريس_بيكل_يو_أساس_ونكومبريس_اند_ونبيكل` | `compress_pickle.io.base.uncompress_and_unpickle` | دالة |
