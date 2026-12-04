"""مولّد تلقائياً — مكتبة django_rest_polymorphic لـ APL.

مكتبة rest_polymorphic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rest_polymorphic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_REST_POLYMORPHIC_FUNCS = {
    "ريست_بوليمورفيك_سيرياليزيرس_بوليمورفيك_سيرياليزير": "rest_polymorphic.serializers.PolymorphicSerializer",
    "ريست_بوليمورفيك_سيرياليزيرس_بوليمورفيك_سيرياليزير_إلى_ريبريسينتاتيون": "rest_polymorphic.serializers.PolymorphicSerializer.to_representation",
    "ريست_بوليمورفيك_سيرياليزيرس_بوليمورفيك_سيرياليزير_إلى_ريساورك_نوع": "rest_polymorphic.serializers.PolymorphicSerializer.to_resource_type",
    "ريست_بوليمورفيك_سيرياليزيرس_بوليمورفيك_سيرياليزير_إلى_ينتيرنال_قيمة": "rest_polymorphic.serializers.PolymorphicSerializer.to_internal_value",
    "ريست_بوليمورفيك_سيرياليزيرس_بوليمورفيك_سيرياليزير_إنشاء": "rest_polymorphic.serializers.PolymorphicSerializer.create",
    "ريست_بوليمورفيك_سيرياليزيرس_بوليمورفيك_سيرياليزير_حدّث": "rest_polymorphic.serializers.PolymorphicSerializer.update",
    "ريست_بوليمورفيك_سيرياليزيرس_بوليمورفيك_سيرياليزير_شغّل_فاليداتيون": "rest_polymorphic.serializers.PolymorphicSerializer.run_validation",
    "ريست_بوليمورفيك_سيرياليزيرس_بوليمورفيك_سيرياليزير_هل_فاليد": "rest_polymorphic.serializers.PolymorphicSerializer.is_valid",
}

DJANGO_REST_POLYMORPHIC_CONSTS = {
}

IMPORT_MODULES = ['rest_polymorphic', 'rest_polymorphic.serializers']
IMPORT_CHECK = r"(?<![\w.])(?:rest_polymorphic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_REST_POLYMORPHIC_HELP = [
    "# django_rest_polymorphic - مكتبة rest_polymorphic للغة APL",
]

_DJANGO_REST_POLYMORPHIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_rest_polymorphic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_REST_POLYMORPHIC_CONSTS:
        return DJANGO_REST_POLYMORPHIC_CONSTS[word]
    if word in DJANGO_REST_POLYMORPHIC_FUNCS:
        return DJANGO_REST_POLYMORPHIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_REST_POLYMORPHIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_REST_POLYMORPHIC_TOKEN.sub(_django_rest_polymorphic_replace, text)
