Last updated: 2026-12-07

# مكتبة sift للغة APL

مكتبة sift للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sift`.

## التثبيت

```
عمار مكتبة تحميل sift
```

أو من داخل مشروعك:

```apl
استورد sift
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sift`، فلازم تكون متسطبة:

```
pip install Sift
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 30، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيفت_كلينت_ريسبونس` | `sift.client.Response` | دالة |
| `سيفت_كلينت_ريسبونس_هل_وك` | `sift.client.Response.is_ok` | دالة |
| `سيفت_كلينت_كلينت` | `sift.client.Client` | دالة |
| `سيفت_كلينت_كلينت_إنشاء_بسب_ميرتشانت_بروفيل` | `sift.client.Client.create_psp_merchant_profile` | دالة |
| `سيفت_كلينت_كلينت_ابلي_سيسيون_ديسيسيون` | `sift.client.Client.apply_session_decision` | دالة |
| `سيفت_كلينت_كلينت_ابلي_كونتينت_ديسيسيون` | `sift.client.Client.apply_content_decision` | دالة |
| `سيفت_كلينت_كلينت_ابلي_وردير_ديسيسيون` | `sift.client.Client.apply_order_decision` | دالة |
| `سيفت_كلينت_كلينت_ابلي_وسير_ديسيسيون` | `sift.client.Client.apply_user_decision` | دالة |
| `سيفت_كلينت_كلينت_تراك` | `sift.client.Client.track` | دالة |
| `سيفت_كلينت_كلينت_جلب_ا_بسب_ميرتشانت_بروفيل` | `sift.client.Client.get_a_psp_merchant_profile` | دالة |
| `سيفت_كلينت_كلينت_جلب_بسب_ميرتشانت_بروفيليس` | `sift.client.Client.get_psp_merchant_profiles` | دالة |
| `سيفت_كلينت_كلينت_جلب_ديسيسيونس` | `sift.client.Client.get_decisions` | دالة |
| `سيفت_كلينت_كلينت_جلب_سيسيون_ديسيسيونس` | `sift.client.Client.get_session_decisions` | دالة |
| `سيفت_كلينت_كلينت_جلب_كونتينت_ديسيسيونس` | `sift.client.Client.get_content_decisions` | دالة |
| `سيفت_كلينت_كلينت_جلب_وردير_ديسيسيونس` | `sift.client.Client.get_order_decisions` | دالة |
| `سيفت_كلينت_كلينت_جلب_وركفلو_ستاتوس` | `sift.client.Client.get_workflow_status` | دالة |
| `سيفت_كلينت_كلينت_جلب_وسير_ديسيسيونس` | `sift.client.Client.get_user_decisions` | دالة |
| `سيفت_كلينت_كلينت_جلب_وسير_سكور` | `sift.client.Client.get_user_score` | دالة |
| `سيفت_كلينت_كلينت_حدّث_بسب_ميرتشانت_بروفيل` | `sift.client.Client.update_psp_merchant_profile` | دالة |
| `سيفت_كلينت_كلينت_ريسكور_وسير` | `sift.client.Client.rescore_user` | دالة |
| `سيفت_كلينت_كلينت_سكور` | `sift.client.Client.score` | دالة |
| `سيفت_كلينت_كلينت_فيريفيكاتيون_تشيك` | `sift.client.Client.verification_check` | دالة |
| `سيفت_كلينت_كلينت_فيريفيكاتيون_ريسيند` | `sift.client.Client.verification_resend` | دالة |
| `سيفت_كلينت_كلينت_فيريفيكاتيون_سيند` | `sift.client.Client.verification_send` | دالة |
| `سيفت_كلينت_كلينت_لابيل` | `sift.client.Client.label` | دالة |
| `سيفت_كلينت_كلينت_ونلابيل` | `sift.client.Client.unlabel` | دالة |
| `سيفت_وتيلس_ديسيمال_ينكودير` | `sift.utils.DecimalEncoder` | دالة |
| `سيفت_وتيلس_ديسيمال_ينكودير_افتراضي` | `sift.utils.DecimalEncoder.default` | دالة |
| `سيفت_وتيلس_كوت_مسار` | `sift.utils.quote_path` | دالة |
| `سيفت_يكسيبتيونس_ابي_استثناء` | `sift.exceptions.ApiException` | دالة |
| `سيفت_فيرسيون` | `sift.VERSION` | ثابت |
| `سيفت_فيرسيون_API_فيرسيون` | `sift.version.API_VERSION` | ثابت |
| `سيفت_فيرسيون_فيرسيون` | `sift.version.VERSION` | ثابت |
| `سيفت_كلينت_API_URL` | `sift.client.API_URL` | ثابت |
| `سيفت_كلينت_API_فيرسيون` | `sift.client.API_VERSION` | ثابت |
| `سيفت_كلينت_فيرسيون` | `sift.client.VERSION` | ثابت |
| `سيفت_كونستانتس_API_URL` | `sift.constants.API_URL` | ثابت |
