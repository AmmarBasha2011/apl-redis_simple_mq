"""مولّد تلقائياً — مكتبة redis_simple_mq لـ APL.

مكتبة simple_mq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simple_mq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDIS_SIMPLE_MQ_FUNCS = {
    "سيمبل_مق_كور_سيمبل_MQ": "simple_mq.core.SimpleMQ",
    "سيمبل_مق_كور_سيمبل_MQ_امسح": "simple_mq.core.SimpleMQ.clear",
    "سيمبل_مق_كور_سيمبل_MQ_حجم": "simple_mq.core.SimpleMQ.size",
    "سيمبل_مق_كور_سيمبل_MQ_ديكويوي": "simple_mq.core.SimpleMQ.dequeue",
    "سيمبل_مق_كور_سيمبل_MQ_ديكويوي_بولك": "simple_mq.core.SimpleMQ.dequeue_bulk",
    "سيمبل_مق_كور_سيمبل_MQ_ينكويوي": "simple_mq.core.SimpleMQ.enqueue",
    "سيمبل_مق_كور_سيمبل_MQ_ينكويوي_بولك": "simple_mq.core.SimpleMQ.enqueue_bulk",
}

REDIS_SIMPLE_MQ_CONSTS = {
    "سيمبل_مق_كور_سيمبل_MQ_REDIS_KEY_بريفيكس": "simple_mq.core.SimpleMQ.REDIS_KEY_PREFIX",
    "سيمبل_مق_كور_سيمبل_MQ_عشوائي_NAME_طول": "simple_mq.core.SimpleMQ.RANDOM_NAME_LENGTH",
}

IMPORT_MODULES = ['simple_mq', 'simple_mq.core']
IMPORT_CHECK = r"(?<![\w.])(?:simple_mq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDIS_SIMPLE_MQ_HELP = [
    "# redis_simple_mq - مكتبة simple_mq للغة APL",
]

_REDIS_SIMPLE_MQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redis_simple_mq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDIS_SIMPLE_MQ_CONSTS:
        return REDIS_SIMPLE_MQ_CONSTS[word]
    if word in REDIS_SIMPLE_MQ_FUNCS:
        return REDIS_SIMPLE_MQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDIS_SIMPLE_MQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDIS_SIMPLE_MQ_TOKEN.sub(_redis_simple_mq_replace, text)
