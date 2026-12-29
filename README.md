Last updated: 2026-12-06

# مكتبة negspacy للغة APL

مكتبة negspacy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `negspacy`.

## التثبيت

```
عمار مكتبة تحميل negspacy
```

أو من داخل مشروعك:

```apl
استورد negspacy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `negspacy`، فلازم تكون متسطبة:

```
pip install negspacy
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيجسباسي_تيرمسيتس_تيرمسيت` | `negspacy.termsets.termset` | دالة |
| `نيجسباسي_تيرمسيتس_تيرمسيت_أضف_باتيرنس` | `negspacy.termsets.termset.add_patterns` | دالة |
| `نيجسباسي_تيرمسيتس_تيرمسيت_احذف_باتيرنس` | `negspacy.termsets.termset.remove_patterns` | دالة |
| `نيجسباسي_تيرمسيتس_تيرمسيت_جلب_باتيرنس` | `negspacy.termsets.termset.get_patterns` | دالة |
| `نيجسباسي_نيجاتيون_نيجيكس` | `negspacy.negation.Negex` | دالة |
| `نيجسباسي_نيجاتيون_نيجيكس_بروسيس_نيجاتيونس` | `negspacy.negation.Negex.process_negations` | دالة |
| `نيجسباسي_نيجاتيون_نيجيكس_بويلد_باتيرنس` | `negspacy.negation.Negex.build_patterns` | دالة |
| `نيجسباسي_نيجاتيون_نيجيكس_تيرميناتيون_باونداريس` | `negspacy.negation.Negex.termination_boundaries` | دالة |
| `نيجسباسي_نيجاتيون_نيجيكس_نيجيكس` | `negspacy.negation.Negex.negex` | دالة |
| `نيجسباسي_نيجاتيون_نيجيكس_يلد_سبانس_ويثين_باونداري` | `negspacy.negation.Negex.yield_spans_within_boundary` | دالة |
