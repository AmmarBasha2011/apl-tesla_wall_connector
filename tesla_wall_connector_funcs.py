"""مولّد تلقائياً — مكتبة tesla_wall_connector لـ APL.

مكتبة tesla_wall_connector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tesla_wall_connector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TESLA_WALL_CONNECTOR_FUNCS = {
    "مكتبة_ابي_API": "tesla_wall_connector.api.API",
    "مكتبة_ابي_API_اسينك_ريكويست": "tesla_wall_connector.api.API.async_request",
    "مكتبة_ابي_API_جلب_ورل": "tesla_wall_connector.api.API.get_url",
    "مكتبة_ابي_API_ديكود_ريسبونس": "tesla_wall_connector.api.API.decode_response",
    "مكتبة_فيتالس_فيتالس": "tesla_wall_connector.vitals.Vitals",
    "مكتبة_فيرسيون_فيرسيون": "tesla_wall_connector.version.Version",
    "مكتبة_ليفيتيم_ليفيتيم": "tesla_wall_connector.lifetime.Lifetime",
    "مكتبة_وال_كونيكتور_وال_كونيكتور": "tesla_wall_connector.wall_connector.WallConnector",
    "مكتبة_وال_كونيكتور_وال_كونيكتور_اسينك_جلب_فيتالس": "tesla_wall_connector.wall_connector.WallConnector.async_get_vitals",
    "مكتبة_وال_كونيكتور_وال_كونيكتور_اسينك_جلب_فيرسيون": "tesla_wall_connector.wall_connector.WallConnector.async_get_version",
    "مكتبة_وال_كونيكتور_وال_كونيكتور_اسينك_جلب_ليفيتيم": "tesla_wall_connector.wall_connector.WallConnector.async_get_lifetime",
    "مكتبة_وال_كونيكتور_وال_كونيكتور_اسينك_جلب_ويفي_ستاتوس": "tesla_wall_connector.wall_connector.WallConnector.async_get_wifi_status",
    "مكتبة_ويفي_ستاتوس_ويفي_ستاتوس": "tesla_wall_connector.wifi_status.WifiStatus",
    "مكتبة_يكسيبتيونس_وال_كونيكتور_خطأ": "tesla_wall_connector.exceptions.WallConnectorError",
    "مكتبة_يكسيبتيونس_وال_كونيكتور_ديكود_خطأ": "tesla_wall_connector.exceptions.WallConnectorDecodeError",
    "مكتبة_يكسيبتيونس_وال_كونيكتور_ديكود_خطأ_جلب_راو_بودي": "tesla_wall_connector.exceptions.WallConnectorDecodeError.get_raw_body",
    "مكتبة_يكسيبتيونس_وال_كونيكتور_كونيكتيون_خطأ": "tesla_wall_connector.exceptions.WallConnectorConnectionError",
    "مكتبة_يكسيبتيونس_وال_كونيكتور_كونيكتيون_مهلة_خطأ": "tesla_wall_connector.exceptions.WallConnectorConnectionTimeoutError",
    "مكتبة_يكسيبتيونس_وال_كونيكتور_يمبتي_ريسبونس_خطأ": "tesla_wall_connector.exceptions.WallConnectorEmptyResponseError",
}

TESLA_WALL_CONNECTOR_CONSTS = {
    "مكتبة_ابي_API_READ_مهلة_مولتيبلير": "tesla_wall_connector.api.API.READ_TIMEOUT_MULTIPLIER",
}

IMPORT_MODULES = ['tesla_wall_connector', 'tesla_wall_connector.api', 'tesla_wall_connector.exceptions', 'tesla_wall_connector.lifetime', 'tesla_wall_connector.version', 'tesla_wall_connector.vitals', 'tesla_wall_connector.wall_connector', 'tesla_wall_connector.wifi_status']
IMPORT_CHECK = r"(?<![\w.])(?:tesla_wall_connector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TESLA_WALL_CONNECTOR_HELP = [
    "# tesla_wall_connector - مكتبة tesla_wall_connector للغة APL",
]

_TESLA_WALL_CONNECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tesla_wall_connector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TESLA_WALL_CONNECTOR_CONSTS:
        return TESLA_WALL_CONNECTOR_CONSTS[word]
    if word in TESLA_WALL_CONNECTOR_FUNCS:
        return TESLA_WALL_CONNECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TESLA_WALL_CONNECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TESLA_WALL_CONNECTOR_TOKEN.sub(_tesla_wall_connector_replace, text)
