Last updated: 2026-12-05

# مكتبة django_guid للغة APL

مكتبة django_guid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `django_guid`.

## التثبيت

```
عمار مكتبة تحميل django_guid
```

أو من داخل مشروعك:

```apl
استورد django_guid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `django_guid`، فلازم تكون متسطبة:

```
pip install django-guid
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 23، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دجانجو_جويد_ابس_دجانجو_جويد_إعداد` | `django_guid.apps.DjangoGuidConfig` | دالة |
| `دجانجو_جويد_ابس_دجانجو_جويد_إعداد_ريدي` | `django_guid.apps.DjangoGuidConfig.ready` | دالة |
| `دجانجو_جويد_ابي_امسح_جويد` | `django_guid.api.clear_guid` | دالة |
| `دجانجو_جويد_ابي_جلب_جويد` | `django_guid.api.get_guid` | دالة |
| `دجانجو_جويد_ابي_ضبط_جويد` | `django_guid.api.set_guid` | دالة |
| `دجانجو_جويد_سجل_فيلتيرس_كوريلاتيون_يد` | `django_guid.log_filters.CorrelationId` | دالة |
| `دجانجو_جويد_سجل_فيلتيرس_كوريلاتيون_يد_صفّي` | `django_guid.log_filters.CorrelationId.filter` | دالة |
| `دجانجو_جويد_سيجنالس_امسح_جويد` | `django_guid.signals.clear_guid` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_أساس_ينتيجراتيون` | `django_guid.integrations.base.Integration` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_أساس_ينتيجراتيون_سيتوب` | `django_guid.integrations.base.Integration.setup` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_أساس_ينتيجراتيون_شغّل` | `django_guid.integrations.base.Integration.run` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_أساس_ينتيجراتيون_كلينوب` | `django_guid.integrations.base.Integration.cleanup` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_إعداد_سيليري_ينتيجراتيون_سيتينجس` | `django_guid.integrations.celery.config.CeleryIntegrationSettings` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_إعداد_سيليري_ينتيجراتيون_سيتينجس_فاليدات` | `django_guid.integrations.celery.config.CeleryIntegrationSettings.validate` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_تسجيل_إعداد_لوجيرس` | `django_guid.integrations.celery.logging.config_loggers` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_سجل_فيلتيرس_سيليري_تراسينج` | `django_guid.integrations.celery.log_filters.CeleryTracing` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_سجل_فيلتيرس_سيليري_تراسينج_صفّي` | `django_guid.integrations.celery.log_filters.CeleryTracing.filter` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_ينتيجراتيون_سيليري_ينتيجراتيون` | `django_guid.integrations.celery.integration.CeleryIntegration` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_ينتيجراتيون_سيليري_ينتيجراتيون_سيتوب` | `django_guid.integrations.celery.integration.CeleryIntegration.setup` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_ينتيجراتيون_سيليري_ينتيجراتيون_شغّل` | `django_guid.integrations.celery.integration.CeleryIntegration.run` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سينتري_سينتري_ينتيجراتيون` | `django_guid.integrations.sentry.SentryIntegration` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سينتري_سينتري_ينتيجراتيون_سيتوب` | `django_guid.integrations.sentry.SentryIntegration.setup` | دالة |
| `دجانجو_جويد_ينتيجراتيونس_سينتري_سينتري_ينتيجراتيون_شغّل` | `django_guid.integrations.sentry.SentryIntegration.run` | دالة |
| `دجانجو_جويد_سجل_فيلتيرس_TYPE_تشيكينج` | `django_guid.log_filters.TYPE_CHECKING` | ثابت |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_إعداد_TYPE_تشيكينج` | `django_guid.integrations.celery.config.TYPE_CHECKING` | ثابت |
| `دجانجو_جويد_ينتيجراتيونس_سيليري_سجل_فيلتيرس_TYPE_تشيكينج` | `django_guid.integrations.celery.log_filters.TYPE_CHECKING` | ثابت |
