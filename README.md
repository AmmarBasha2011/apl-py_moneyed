Last updated: 2026-12-04

# مكتبة py_moneyed للغة APL

مكتبة moneyed للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `moneyed`.

## التثبيت

```
عمار مكتبة تحميل py_moneyed
```

أو من داخل مشروعك:

```apl
استورد moneyed
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `moneyed`، فلازم تكون متسطبة:

```
pip install py-moneyed
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 16، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مونيد_كلاسيس_أضف_كورينسي` | `moneyed.classes.add_currency` | دالة |
| `مونيد_كلاسيس_جلب_كاونتري_اسم` | `moneyed.classes.get_country_name` | دالة |
| `مونيد_كلاسيس_جلب_كورينسي` | `moneyed.classes.get_currency` | دالة |
| `مونيد_كلاسيس_جلب_كورينسيس_من_كاونتري` | `moneyed.classes.get_currencies_of_country` | دالة |
| `مونيد_كلاسيس_سوبورتس_نيج` | `moneyed.classes.SupportsNeg` | دالة |
| `مونيد_كلاسيس_فورك_ديسيمال` | `moneyed.classes.force_decimal` | دالة |
| `مونيد_كلاسيس_قائمة_كل_كورينسيس` | `moneyed.classes.list_all_currencies` | دالة |
| `مونيد_كلاسيس_كورينسي` | `moneyed.classes.Currency` | دالة |
| `مونيد_كلاسيس_كورينسي_جلب_اسم` | `moneyed.classes.Currency.get_name` | دالة |
| `مونيد_كلاسيس_كورينسي_دويس_نوت_يكسيست` | `moneyed.classes.CurrencyDoesNotExist` | دالة |
| `مونيد_كلاسيس_موني` | `moneyed.classes.Money` | دالة |
| `مونيد_كلاسيس_موني_جلب_اماونت_ين_سوب_ونيت` | `moneyed.classes.Money.get_amount_in_sub_unit` | دالة |
| `مونيد_كلاسيس_موني_راوند` | `moneyed.classes.Money.round` | دالة |
| `مونيد_كلاسيس_موني_كومباريسون_خطأ` | `moneyed.classes.MoneyComparisonError` | دالة |
| `مونيد_ل_10_ن_فورمات_موني` | `moneyed.l10n.format_money` | دالة |
| `مونيد_وتيلس_مخزّن_بروبيرتي` | `moneyed.utils.cached_property` | دالة |
| `مونيد_TYPE_تشيكينج` | `moneyed.TYPE_CHECKING` | ثابت |
| `مونيد_كلاسيس_TYPE_تشيكينج` | `moneyed.classes.TYPE_CHECKING` | ثابت |
| `مونيد_ل_10_ن_LC_نوميريك` | `moneyed.l10n.LC_NUMERIC` | ثابت |
| `مونيد_ل_10_ن_TYPE_تشيكينج` | `moneyed.l10n.TYPE_CHECKING` | ثابت |
| `مونيد_وتيلس_TYPE_تشيكينج` | `moneyed.utils.TYPE_CHECKING` | ثابت |
