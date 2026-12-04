# مكتبة bincopy للغة APL

مكتبة bincopy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bincopy`.

## التثبيت

```
عمار مكتبة تحميل bincopy
```

أو من داخل مشروعك:

```apl
استورد bincopy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bincopy`، فلازم تكون متسطبة:

```
pip install bincopy
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 55، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينكوبي_أضف_بيانات_خطأ` | `bincopy.AddDataError` | دالة |
| `بينكوبي_باك_سريك` | `bincopy.pack_srec` | دالة |
| `بينكوبي_باك_يهيكس` | `bincopy.pack_ihex` | دالة |
| `بينكوبي_بريتي_تي_تكست` | `bincopy.pretty_ti_txt` | دالة |
| `بينكوبي_بريتي_سريك` | `bincopy.pretty_srec` | دالة |
| `بينكوبي_بريتي_يهيكس` | `bincopy.pretty_ihex` | دالة |
| `بينكوبي_بين_ملف` | `bincopy.BinFile` | دالة |
| `بينكوبي_بين_ملف_أضف` | `bincopy.BinFile.add` | دالة |
| `بينكوبي_بين_ملف_أضف_بيناري` | `bincopy.BinFile.add_binary` | دالة |
| `بينكوبي_بين_ملف_أضف_بيناري_ملف` | `bincopy.BinFile.add_binary_file` | دالة |
| `بينكوبي_بين_ملف_أضف_تي_تكست` | `bincopy.BinFile.add_ti_txt` | دالة |
| `بينكوبي_بين_ملف_أضف_تي_تكست_ملف` | `bincopy.BinFile.add_ti_txt_file` | دالة |
| `بينكوبي_بين_ملف_أضف_سريك` | `bincopy.BinFile.add_srec` | دالة |
| `بينكوبي_بين_ملف_أضف_سريك_ملف` | `bincopy.BinFile.add_srec_file` | دالة |
| `بينكوبي_بين_ملف_أضف_فيريلوج_فميم` | `bincopy.BinFile.add_verilog_vmem` | دالة |
| `بينكوبي_بين_ملف_أضف_فيريلوج_فميم_ملف` | `bincopy.BinFile.add_verilog_vmem_file` | دالة |
| `بينكوبي_بين_ملف_أضف_ملف` | `bincopy.BinFile.add_file` | دالة |
| `بينكوبي_بين_ملف_أضف_ميكروتشيب_هيكس` | `bincopy.BinFile.add_microchip_hex` | دالة |
| `بينكوبي_بين_ملف_أضف_ميكروتشيب_هيكس_ملف` | `bincopy.BinFile.add_microchip_hex_file` | دالة |
| `بينكوبي_بين_ملف_أضف_يلف` | `bincopy.BinFile.add_elf` | دالة |
| `بينكوبي_بين_ملف_أضف_يلف_ملف` | `bincopy.BinFile.add_elf_file` | دالة |
| `بينكوبي_بين_ملف_أضف_يهيكس` | `bincopy.BinFile.add_ihex` | دالة |
| `بينكوبي_بين_ملف_أضف_يهيكس_ملف` | `bincopy.BinFile.add_ihex_file` | دالة |
| `بينكوبي_بين_ملف_اس_اري` | `bincopy.BinFile.as_array` | دالة |
| `بينكوبي_بين_ملف_اس_بيناري` | `bincopy.BinFile.as_binary` | دالة |
| `بينكوبي_بين_ملف_اس_تي_تكست` | `bincopy.BinFile.as_ti_txt` | دالة |
| `بينكوبي_بين_ملف_اس_سريك` | `bincopy.BinFile.as_srec` | دالة |
| `بينكوبي_بين_ملف_اس_فيريلوج_فميم` | `bincopy.BinFile.as_verilog_vmem` | دالة |
| `بينكوبي_بين_ملف_اس_ميكروتشيب_هيكس` | `bincopy.BinFile.as_microchip_hex` | دالة |
| `بينكوبي_بين_ملف_اس_هيكسدومب` | `bincopy.BinFile.as_hexdump` | دالة |
| `بينكوبي_بين_ملف_اس_يهيكس` | `bincopy.BinFile.as_ihex` | دالة |
| `بينكوبي_بين_ملف_استثناء` | `bincopy.BinFile.exclude` | دالة |
| `بينكوبي_بين_ملف_فيل` | `bincopy.BinFile.fill` | دالة |
| `بينكوبي_بين_ملف_كروب` | `bincopy.BinFile.crop` | دالة |
| `بينكوبي_بين_ملف_لياوت` | `bincopy.BinFile.layout` | دالة |
| `بينكوبي_بين_ملف_معلومات` | `bincopy.BinFile.info` | دالة |
| `بينكوبي_خطأ` | `bincopy.Error` | دالة |
| `بينكوبي_سيجمينت` | `bincopy.Segment` | دالة |
| `بينكوبي_سيجمينت_أضف_بيانات` | `bincopy.Segment.add_data` | دالة |
| `بينكوبي_سيجمينت_احذف_بيانات` | `bincopy.Segment.remove_data` | دالة |
| `بينكوبي_سيجمينت_تشونكس` | `bincopy.Segment.chunks` | دالة |
| `بينكوبي_سيجمينتس` | `bincopy.Segments` | دالة |
| `بينكوبي_سيجمينتس_أضف` | `bincopy.Segments.add` | دالة |
| `بينكوبي_سيجمينتس_احذف` | `bincopy.Segments.remove` | دالة |
| `بينكوبي_سيجمينتس_تشونكس` | `bincopy.Segments.chunks` | دالة |
| `بينكوبي_كرك_سريك` | `bincopy.crc_srec` | دالة |
| `بينكوبي_كرك_يهيكس` | `bincopy.crc_ihex` | دالة |
| `بينكوبي_كومينت_ريموفير` | `bincopy.comment_remover` | دالة |
| `بينكوبي_هل_تي_تكست` | `bincopy.is_ti_txt` | دالة |
| `بينكوبي_هل_سريك` | `bincopy.is_srec` | دالة |
| `بينكوبي_هل_فيريلوج_فميم` | `bincopy.is_verilog_vmem` | دالة |
| `بينكوبي_هل_يهيكس` | `bincopy.is_ihex` | دالة |
| `بينكوبي_ونباك_سريك` | `bincopy.unpack_srec` | دالة |
| `بينكوبي_ونباك_يهيكس` | `bincopy.unpack_ihex` | دالة |
| `بينكوبي_ونسوبورتيد_ملف_فورمات_خطأ` | `bincopy.UnsupportedFileFormatError` | دالة |
| `بينكوبي_IHEX_DATA` | `bincopy.IHEX_DATA` | ثابت |
| `بينكوبي_IHEX_END_OF_FILE` | `bincopy.IHEX_END_OF_FILE` | ثابت |
| `بينكوبي_IHEX_START_سيجمينت_ادريس` | `bincopy.IHEX_START_SEGMENT_ADDRESS` | ثابت |
| `بينكوبي_IHEX_START_لينير_ادريس` | `bincopy.IHEX_START_LINEAR_ADDRESS` | ثابت |
| `بينكوبي_IHEX_يكستينديد_سيجمينت_ادريس` | `bincopy.IHEX_EXTENDED_SEGMENT_ADDRESS` | ثابت |
| `بينكوبي_IHEX_يكستينديد_لينير_ادريس` | `bincopy.IHEX_EXTENDED_LINEAR_ADDRESS` | ثابت |
| `بينكوبي_TI_TXT_BYTES_PER_LINE` | `bincopy.TI_TXT_BYTES_PER_LINE` | ثابت |
| `بينكوبي_افتراضي_WORD_SIZE_BITS` | `bincopy.DEFAULT_WORD_SIZE_BITS` | ثابت |
