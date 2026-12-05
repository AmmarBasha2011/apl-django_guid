"""مولّد تلقائياً — مكتبة django_guid لـ APL.

مكتبة django_guid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_guid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_GUID_FUNCS = {
    "دجانجو_جويد_ابس_دجانجو_جويد_إعداد": "django_guid.apps.DjangoGuidConfig",
    "دجانجو_جويد_ابس_دجانجو_جويد_إعداد_ريدي": "django_guid.apps.DjangoGuidConfig.ready",
    "دجانجو_جويد_ابي_امسح_جويد": "django_guid.api.clear_guid",
    "دجانجو_جويد_ابي_جلب_جويد": "django_guid.api.get_guid",
    "دجانجو_جويد_ابي_ضبط_جويد": "django_guid.api.set_guid",
    "دجانجو_جويد_سجل_فيلتيرس_كوريلاتيون_يد": "django_guid.log_filters.CorrelationId",
    "دجانجو_جويد_سجل_فيلتيرس_كوريلاتيون_يد_صفّي": "django_guid.log_filters.CorrelationId.filter",
    "دجانجو_جويد_سيجنالس_امسح_جويد": "django_guid.signals.clear_guid",
    "دجانجو_جويد_ينتيجراتيونس_أساس_ينتيجراتيون": "django_guid.integrations.base.Integration",
    "دجانجو_جويد_ينتيجراتيونس_أساس_ينتيجراتيون_سيتوب": "django_guid.integrations.base.Integration.setup",
    "دجانجو_جويد_ينتيجراتيونس_أساس_ينتيجراتيون_شغّل": "django_guid.integrations.base.Integration.run",
    "دجانجو_جويد_ينتيجراتيونس_أساس_ينتيجراتيون_كلينوب": "django_guid.integrations.base.Integration.cleanup",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_إعداد_سيليري_ينتيجراتيون_سيتينجس": "django_guid.integrations.celery.config.CeleryIntegrationSettings",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_إعداد_سيليري_ينتيجراتيون_سيتينجس_فاليدات": "django_guid.integrations.celery.config.CeleryIntegrationSettings.validate",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_تسجيل_إعداد_لوجيرس": "django_guid.integrations.celery.logging.config_loggers",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_سجل_فيلتيرس_سيليري_تراسينج": "django_guid.integrations.celery.log_filters.CeleryTracing",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_سجل_فيلتيرس_سيليري_تراسينج_صفّي": "django_guid.integrations.celery.log_filters.CeleryTracing.filter",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_ينتيجراتيون_سيليري_ينتيجراتيون": "django_guid.integrations.celery.integration.CeleryIntegration",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_ينتيجراتيون_سيليري_ينتيجراتيون_سيتوب": "django_guid.integrations.celery.integration.CeleryIntegration.setup",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_ينتيجراتيون_سيليري_ينتيجراتيون_شغّل": "django_guid.integrations.celery.integration.CeleryIntegration.run",
    "دجانجو_جويد_ينتيجراتيونس_سينتري_سينتري_ينتيجراتيون": "django_guid.integrations.sentry.SentryIntegration",
    "دجانجو_جويد_ينتيجراتيونس_سينتري_سينتري_ينتيجراتيون_سيتوب": "django_guid.integrations.sentry.SentryIntegration.setup",
    "دجانجو_جويد_ينتيجراتيونس_سينتري_سينتري_ينتيجراتيون_شغّل": "django_guid.integrations.sentry.SentryIntegration.run",
}

DJANGO_GUID_CONSTS = {
    "دجانجو_جويد_سجل_فيلتيرس_TYPE_تشيكينج": "django_guid.log_filters.TYPE_CHECKING",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_إعداد_TYPE_تشيكينج": "django_guid.integrations.celery.config.TYPE_CHECKING",
    "دجانجو_جويد_ينتيجراتيونس_سيليري_سجل_فيلتيرس_TYPE_تشيكينج": "django_guid.integrations.celery.log_filters.TYPE_CHECKING",
}

IMPORT_MODULES = ['django_guid', 'django_guid.api', 'django_guid.apps', 'django_guid.integrations.base', 'django_guid.integrations.celery.config', 'django_guid.integrations.celery.integration', 'django_guid.integrations.celery.log_filters', 'django_guid.integrations.celery.logging', 'django_guid.integrations.sentry', 'django_guid.log_filters', 'django_guid.signals']
IMPORT_CHECK = r"(?<![\w.])(?:django_guid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_GUID_HELP = [
    "# django_guid - مكتبة django_guid للغة APL",
]

_DJANGO_GUID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_guid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_GUID_CONSTS:
        return DJANGO_GUID_CONSTS[word]
    if word in DJANGO_GUID_FUNCS:
        return DJANGO_GUID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_GUID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_GUID_TOKEN.sub(_django_guid_replace, text)
