Last updated: 2026-12-05

# مكتبة jsf للغة APL

مكتبة jsf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsf`.

## التثبيت

```
عمار مكتبة تحميل jsf
```

أو من داخل مشروعك:

```apl
استورد jsf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsf`، فلازم تكون متسطبة:

```
pip install jsf
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 62، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسف_بارسير_JSF` | `jsf.parser.JSF` | دالة |
| `جسف_بارسير_JSF_إلى_جسون` | `jsf.parser.JSF.to_json` | دالة |
| `جسف_بارسير_JSF_بيدانتيك` | `jsf.parser.JSF.pydantic` | دالة |
| `جسف_بارسير_JSF_جينيرات` | `jsf.parser.JSF.generate` | دالة |
| `جسف_بارسير_JSF_جينيرات_اند_فاليدات` | `jsf.parser.JSF.generate_and_validate` | دالة |
| `جسف_بارسير_JSF_فروم_جسون` | `jsf.parser.JSF.from_json` | دالة |
| `جسف_ستشيما_أنواع_أساس_أساس_ستشيما` | `jsf.schema_types.base.BaseSchema` | دالة |
| `جسف_ستشيما_أنواع_أساس_أساس_ستشيما_إلى_بيدانتيك` | `jsf.schema_types.base.BaseSchema.to_pydantic` | دالة |
| `جسف_ستشيما_أنواع_أساس_أساس_ستشيما_جينيرات` | `jsf.schema_types.base.BaseSchema.generate` | دالة |
| `جسف_ستشيما_أنواع_أساس_أساس_ستشيما_فروم_قاموس` | `jsf.schema_types.base.BaseSchema.from_dict` | دالة |
| `جسف_ستشيما_أنواع_أساس_أساس_ستشيما_موديل` | `jsf.schema_types.base.BaseSchema.model` | دالة |
| `جسف_ستشيما_أنواع_أساس_بروفيدير_نوت_ضبط_استثناء` | `jsf.schema_types.base.ProviderNotSetException` | دالة |
| `جسف_ستشيما_أنواع_اري_اري` | `jsf.schema_types.array.Array` | دالة |
| `جسف_ستشيما_أنواع_اري_اري_جينيرات` | `jsf.schema_types.array.Array.generate` | دالة |
| `جسف_ستشيما_أنواع_اري_اري_فروم_قاموس` | `jsf.schema_types.array.Array.from_dict` | دالة |
| `جسف_ستشيما_أنواع_اري_اري_موديل` | `jsf.schema_types.array.Array.model` | دالة |
| `جسف_ستشيما_أنواع_الوف_كل_من` | `jsf.schema_types.allof.AllOf` | دالة |
| `جسف_ستشيما_أنواع_الوف_كل_من_جينيرات` | `jsf.schema_types.allof.AllOf.generate` | دالة |
| `جسف_ستشيما_أنواع_الوف_كل_من_فروم_قاموس` | `jsf.schema_types.allof.AllOf.from_dict` | دالة |
| `جسف_ستشيما_أنواع_الوف_كل_من_موديل` | `jsf.schema_types.allof.AllOf.model` | دالة |
| `جسف_ستشيما_أنواع_انيوف_أي_من` | `jsf.schema_types.anyof.AnyOf` | دالة |
| `جسف_ستشيما_أنواع_انيوف_أي_من_جينيرات` | `jsf.schema_types.anyof.AnyOf.generate` | دالة |
| `جسف_ستشيما_أنواع_انيوف_أي_من_فروم_قاموس` | `jsf.schema_types.anyof.AnyOf.from_dict` | دالة |
| `جسف_ستشيما_أنواع_انيوف_أي_من_موديل` | `jsf.schema_types.anyof.AnyOf.model` | دالة |
| `جسف_ستشيما_أنواع_بولين_بولين` | `jsf.schema_types.boolean.Boolean` | دالة |
| `جسف_ستشيما_أنواع_بولين_بولين_جينيرات` | `jsf.schema_types.boolean.Boolean.generate` | دالة |
| `جسف_ستشيما_أنواع_بولين_بولين_فروم_قاموس` | `jsf.schema_types.boolean.Boolean.from_dict` | دالة |
| `جسف_ستشيما_أنواع_بولين_بولين_موديل` | `jsf.schema_types.boolean.Boolean.model` | دالة |
| `جسف_ستشيما_أنواع_رقم_رقم` | `jsf.schema_types.number.Number` | دالة |
| `جسف_ستشيما_أنواع_رقم_رقم_جينيرات` | `jsf.schema_types.number.Number.generate` | دالة |
| `جسف_ستشيما_أنواع_رقم_رقم_فروم_قاموس` | `jsf.schema_types.number.Number.from_dict` | دالة |
| `جسف_ستشيما_أنواع_رقم_رقم_موديل` | `jsf.schema_types.number.Number.model` | دالة |
| `جسف_ستشيما_أنواع_رقم_ينتيجير` | `jsf.schema_types.number.Integer` | دالة |
| `جسف_ستشيما_أنواع_رقم_ينتيجير_جينيرات` | `jsf.schema_types.number.Integer.generate` | دالة |
| `جسف_ستشيما_أنواع_رقم_ينتيجير_فروم_قاموس` | `jsf.schema_types.number.Integer.from_dict` | دالة |
| `جسف_ستشيما_أنواع_رقم_ينتيجير_موديل` | `jsf.schema_types.number.Integer.model` | دالة |
| `جسف_ستشيما_أنواع_نص_تيمبورال_دوراتيون` | `jsf.schema_types.string.temporal_duration` | دالة |
| `جسف_ستشيما_أنواع_نص_فاك_دوراتيون` | `jsf.schema_types.string.fake_duration` | دالة |
| `جسف_ستشيما_أنواع_نص_موستلي_زيرو_راندينت` | `jsf.schema_types.string.mostly_zero_randint` | دالة |
| `جسف_ستشيما_أنواع_نص_نص` | `jsf.schema_types.string.String` | دالة |
| `جسف_ستشيما_أنواع_نص_نص_جينيرات` | `jsf.schema_types.string.String.generate` | دالة |
| `جسف_ستشيما_أنواع_نص_نص_فروم_قاموس` | `jsf.schema_types.string.String.from_dict` | دالة |
| `جسف_ستشيما_أنواع_نص_نص_موديل` | `jsf.schema_types.string.String.model` | دالة |
| `جسف_ستشيما_أنواع_نول_نول` | `jsf.schema_types.null.Null` | دالة |
| `جسف_ستشيما_أنواع_نول_نول_جينيرات` | `jsf.schema_types.null.Null.generate` | دالة |
| `جسف_ستشيما_أنواع_نول_نول_فروم_قاموس` | `jsf.schema_types.null.Null.from_dict` | دالة |
| `جسف_ستشيما_أنواع_نول_نول_موديل` | `jsf.schema_types.null.Null.model` | دالة |
| `جسف_ستشيما_أنواع_وبجيكت_بروبيرتي_ناميس` | `jsf.schema_types.object.PropertyNames` | دالة |
| `جسف_ستشيما_أنواع_وبجيكت_وبجيكت` | `jsf.schema_types.object.Object` | دالة |
| `جسف_ستشيما_أنواع_وبجيكت_وبجيكت_جينيرات` | `jsf.schema_types.object.Object.generate` | دالة |
| `جسف_ستشيما_أنواع_وبجيكت_وبجيكت_شاولد_كيب` | `jsf.schema_types.object.Object.should_keep` | دالة |
| `جسف_ستشيما_أنواع_وبجيكت_وبجيكت_فروم_قاموس` | `jsf.schema_types.object.Object.from_dict` | دالة |
| `جسف_ستشيما_أنواع_وبجيكت_وبجيكت_موديل` | `jsf.schema_types.object.Object.model` | دالة |
| `جسف_ستشيما_أنواع_ونيوف_واحد_من` | `jsf.schema_types.oneof.OneOf` | دالة |
| `جسف_ستشيما_أنواع_ونيوف_واحد_من_جينيرات` | `jsf.schema_types.oneof.OneOf.generate` | دالة |
| `جسف_ستشيما_أنواع_ونيوف_واحد_من_فروم_قاموس` | `jsf.schema_types.oneof.OneOf.from_dict` | دالة |
| `جسف_ستشيما_أنواع_ونيوف_واحد_من_موديل` | `jsf.schema_types.oneof.OneOf.model` | دالة |
| `جسف_ستشيما_أنواع_ينوم_JSF_ينوم` | `jsf.schema_types.enum.JSFEnum` | دالة |
| `جسف_ستشيما_أنواع_ينوم_JSF_ينوم_جينيرات` | `jsf.schema_types.enum.JSFEnum.generate` | دالة |
| `جسف_ستشيما_أنواع_ينوم_JSF_ينوم_فروم_قاموس` | `jsf.schema_types.enum.JSFEnum.from_dict` | دالة |
| `جسف_ستشيما_أنواع_ينوم_JSF_ينوم_موديل` | `jsf.schema_types.enum.JSFEnum.model` | دالة |
| `جسف_كلي_مين` | `jsf.cli.main` | دالة |
| `جسف_ستشيما_أنواع_نص_PARAM_باتيرن` | `jsf.schema_types.string.PARAM_PATTERN` | ثابت |
| `جسف_ستشيما_أنواع_نص_URI_باتيرن` | `jsf.schema_types.string.URI_PATTERN` | ثابت |
| `جسف_ستشيما_أنواع_نص_فراجمينت` | `jsf.schema_types.string.FRAGMENT` | ثابت |
