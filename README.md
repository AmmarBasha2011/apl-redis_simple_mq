Last updated: 2026-12-11

# مكتبة redis_simple_mq للغة APL

مكتبة simple_mq للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `simple_mq`.

## التثبيت

```
عمار مكتبة تحميل redis_simple_mq
```

أو من داخل مشروعك:

```apl
استورد simple_mq
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `simple_mq`، فلازم تكون متسطبة:

```
pip install redis-simple-mq
```

## الكلمات اللي بتضيفها

**9 عنصراً عربياً** (الدوال: 7، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمبل_مق_كور_سيمبل_MQ` | `simple_mq.core.SimpleMQ` | دالة |
| `سيمبل_مق_كور_سيمبل_MQ_امسح` | `simple_mq.core.SimpleMQ.clear` | دالة |
| `سيمبل_مق_كور_سيمبل_MQ_حجم` | `simple_mq.core.SimpleMQ.size` | دالة |
| `سيمبل_مق_كور_سيمبل_MQ_ديكويوي` | `simple_mq.core.SimpleMQ.dequeue` | دالة |
| `سيمبل_مق_كور_سيمبل_MQ_ديكويوي_بولك` | `simple_mq.core.SimpleMQ.dequeue_bulk` | دالة |
| `سيمبل_مق_كور_سيمبل_MQ_ينكويوي` | `simple_mq.core.SimpleMQ.enqueue` | دالة |
| `سيمبل_مق_كور_سيمبل_MQ_ينكويوي_بولك` | `simple_mq.core.SimpleMQ.enqueue_bulk` | دالة |
| `سيمبل_مق_كور_سيمبل_MQ_REDIS_KEY_بريفيكس` | `simple_mq.core.SimpleMQ.REDIS_KEY_PREFIX` | ثابت |
| `سيمبل_مق_كور_سيمبل_MQ_عشوائي_NAME_طول` | `simple_mq.core.SimpleMQ.RANDOM_NAME_LENGTH` | ثابت |
