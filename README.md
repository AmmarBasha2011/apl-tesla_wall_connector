# مكتبة tesla_wall_connector للغة APL

مكتبة tesla_wall_connector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tesla_wall_connector`.

## التثبيت

```
عمار مكتبة تحميل tesla_wall_connector
```

أو من داخل مشروعك:

```apl
استورد tesla_wall_connector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tesla_wall_connector`، فلازم تكون متسطبة:

```
pip install tesla-wall-connector
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 19، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_ابي_API` | `tesla_wall_connector.api.API` | دالة |
| `مكتبة_ابي_API_اسينك_ريكويست` | `tesla_wall_connector.api.API.async_request` | دالة |
| `مكتبة_ابي_API_جلب_ورل` | `tesla_wall_connector.api.API.get_url` | دالة |
| `مكتبة_ابي_API_ديكود_ريسبونس` | `tesla_wall_connector.api.API.decode_response` | دالة |
| `مكتبة_فيتالس_فيتالس` | `tesla_wall_connector.vitals.Vitals` | دالة |
| `مكتبة_فيرسيون_فيرسيون` | `tesla_wall_connector.version.Version` | دالة |
| `مكتبة_ليفيتيم_ليفيتيم` | `tesla_wall_connector.lifetime.Lifetime` | دالة |
| `مكتبة_وال_كونيكتور_وال_كونيكتور` | `tesla_wall_connector.wall_connector.WallConnector` | دالة |
| `مكتبة_وال_كونيكتور_وال_كونيكتور_اسينك_جلب_فيتالس` | `tesla_wall_connector.wall_connector.WallConnector.async_get_vitals` | دالة |
| `مكتبة_وال_كونيكتور_وال_كونيكتور_اسينك_جلب_فيرسيون` | `tesla_wall_connector.wall_connector.WallConnector.async_get_version` | دالة |
| `مكتبة_وال_كونيكتور_وال_كونيكتور_اسينك_جلب_ليفيتيم` | `tesla_wall_connector.wall_connector.WallConnector.async_get_lifetime` | دالة |
| `مكتبة_وال_كونيكتور_وال_كونيكتور_اسينك_جلب_ويفي_ستاتوس` | `tesla_wall_connector.wall_connector.WallConnector.async_get_wifi_status` | دالة |
| `مكتبة_ويفي_ستاتوس_ويفي_ستاتوس` | `tesla_wall_connector.wifi_status.WifiStatus` | دالة |
| `مكتبة_يكسيبتيونس_وال_كونيكتور_خطأ` | `tesla_wall_connector.exceptions.WallConnectorError` | دالة |
| `مكتبة_يكسيبتيونس_وال_كونيكتور_ديكود_خطأ` | `tesla_wall_connector.exceptions.WallConnectorDecodeError` | دالة |
| `مكتبة_يكسيبتيونس_وال_كونيكتور_ديكود_خطأ_جلب_راو_بودي` | `tesla_wall_connector.exceptions.WallConnectorDecodeError.get_raw_body` | دالة |
| `مكتبة_يكسيبتيونس_وال_كونيكتور_كونيكتيون_خطأ` | `tesla_wall_connector.exceptions.WallConnectorConnectionError` | دالة |
| `مكتبة_يكسيبتيونس_وال_كونيكتور_كونيكتيون_مهلة_خطأ` | `tesla_wall_connector.exceptions.WallConnectorConnectionTimeoutError` | دالة |
| `مكتبة_يكسيبتيونس_وال_كونيكتور_يمبتي_ريسبونس_خطأ` | `tesla_wall_connector.exceptions.WallConnectorEmptyResponseError` | دالة |
| `مكتبة_ابي_API_READ_مهلة_مولتيبلير` | `tesla_wall_connector.api.API.READ_TIMEOUT_MULTIPLIER` | ثابت |
