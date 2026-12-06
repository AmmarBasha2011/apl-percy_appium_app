"""مولّد تلقائياً — مكتبة percy_appium_app لـ APL.

مكتبة percy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية percy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERCY_APPIUM_APP_FUNCS = {
    "بيرسي_بروفيديرس_اب_اوتومات_اب_اوتومات": "percy.providers.app_automate.AppAutomate",
    "بيرسي_بروفيديرس_اب_اوتومات_اب_اوتومات_سكرينشوت": "percy.providers.app_automate.AppAutomate.screenshot",
    "بيرسي_بروفيديرس_اب_اوتومات_اب_اوتومات_سوبورتس": "percy.providers.app_automate.AppAutomate.supports",
    "بيرسي_بروفيديرس_اب_اوتومات_اب_اوتومات_ضبط_ديبوج_ورل": "percy.providers.app_automate.AppAutomate.set_debug_url",
    "بيرسي_بروفيديرس_اب_اوتومات_اب_اوتومات_يكسيكوت_بيرسي_سكرينشوت": "percy.providers.app_automate.AppAutomate.execute_percy_screenshot",
    "بيرسي_بروفيديرس_اب_اوتومات_اب_اوتومات_يكسيكوت_بيرسي_سكرينشوت_بداية": "percy.providers.app_automate.AppAutomate.execute_percy_screenshot_begin",
    "بيرسي_بروفيديرس_اب_اوتومات_اب_اوتومات_يكسيكوت_بيرسي_سكرينشوت_نهاية": "percy.providers.app_automate.AppAutomate.execute_percy_screenshot_end",
    "بيرسي_بروفيديرس_بروفيدير_ريسولفير_بروفيدير_ريسولفير": "percy.providers.provider_resolver.ProviderResolver",
    "بيرسي_بروفيديرس_بروفيدير_ريسولفير_بروفيدير_ريسولفير_ريسولف": "percy.providers.provider_resolver.ProviderResolver.resolve",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير": "percy.providers.generic_provider.GenericProvider",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_جلب_ديبوج_ورل": "percy.providers.generic_provider.GenericProvider.get_debug_url",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_جلب_ديفيك_اسم": "percy.providers.generic_provider.GenericProvider.get_device_name",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_جلب_ريجيون_وبجيكت": "percy.providers.generic_provider.GenericProvider.get_region_object",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_جلب_ريجيونس_حسب_كسباث": "percy.providers.generic_provider.GenericProvider.get_regions_by_xpath",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_جلب_ريجيونس_حسب_لوكاتيون": "percy.providers.generic_provider.GenericProvider.get_regions_by_location",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_جلب_ريجيونس_حسب_يدس": "percy.providers.generic_provider.GenericProvider.get_regions_by_ids",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_جلب_ريجيونس_حسب_يليمينتس": "percy.providers.generic_provider.GenericProvider.get_regions_by_elements",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_سكرينشوت": "percy.providers.generic_provider.GenericProvider.screenshot",
    "بيرسي_بروفيديرس_جينيريك_بروفيدير_جينيريك_بروفيدير_سوبورتس": "percy.providers.generic_provider.GenericProvider.supports",
    "بيرسي_بيرسي_سنابشوت": "percy.percySnapshot",
    "بيرسي_بيرسي_سنابشوت_2": "percy.percy_snapshot",
    "بيرسي_سكرينشوت_بيرسي_سكرينشوت": "percy.screenshot.percy_screenshot",
    "بيرسي_كومون_ريسولف_ريموت_ورل": "percy.common.resolve_remote_url",
    "بيرسي_كومون_سجل": "percy.common.log",
    "بيرسي_ليب_اب_بيرسي_اب_بيرسي": "percy.lib.app_percy.AppPercy",
    "بيرسي_ليب_اب_بيرسي_اب_بيرسي_سكرينشوت": "percy.lib.app_percy.AppPercy.screenshot",
    "بيرسي_ليب_بيرسي_اوتومات_بيرسي_عند_اوتومات": "percy.lib.percy_automate.PercyOnAutomate",
    "بيرسي_ليب_بيرسي_اوتومات_بيرسي_عند_اوتومات_سكرينشوت": "percy.lib.percy_automate.PercyOnAutomate.screenshot",
    "بيرسي_ليب_بيرسي_خيارات_بيرسي_خيارات": "percy.lib.percy_options.PercyOptions",
    "بيرسي_ليب_تيل_تيل": "percy.lib.tile.Tile",
    "بيرسي_ليب_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "percy.lib.cache.Cache",
    "بيرسي_ليب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة": "percy.lib.cache.Cache.get_cache",
    "بيرسي_ليب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ضبط_ذاكرة_مؤقتة": "percy.lib.cache.Cache.set_cache",
    "بيرسي_ليب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كلينوب_ذاكرة_مؤقتة": "percy.lib.cache.Cache.cleanup_cache",
    "بيرسي_ليب_ريجيون_ريجيون": "percy.lib.region.Region",
    "بيرسي_ليب_ريجيون_ريجيون_هل_فاليد": "percy.lib.region.Region.is_valid",
    "بيرسي_ليب_كلي_غلاف_CLI_غلاف": "percy.lib.cli_wrapper.CLIWrapper",
    "بيرسي_ليب_كلي_غلاف_CLI_غلاف_بوست_بو_سكرينشوتس": "percy.lib.cli_wrapper.CLIWrapper.post_poa_screenshots",
    "بيرسي_ليب_كلي_غلاف_CLI_غلاف_بوست_سكرينشوتس": "percy.lib.cli_wrapper.CLIWrapper.post_screenshots",
    "بيرسي_ليب_كلي_غلاف_CLI_غلاف_بوست_فيليد_يفينت": "percy.lib.cli_wrapper.CLIWrapper.post_failed_event",
    "بيرسي_ليب_كلي_غلاف_CLI_غلاف_هل_بيرسي_ينابليد": "percy.lib.cli_wrapper.CLIWrapper.is_percy_enabled",
    "بيرسي_ليب_يجنور_ريجيون_يجنور_ريجيون": "percy.lib.ignore_region.IgnoreRegion",
    "بيرسي_ميتاداتا_اندرويد_ميتاداتا_اندرويد_ميتاداتا": "percy.metadata.android_metadata.AndroidMetadata",
    "بيرسي_ميتاداتا_اندرويد_ميتاداتا_اندرويد_ميتاداتا_جلب_سيستيم_بارس": "percy.metadata.android_metadata.AndroidMetadata.get_system_bars",
    "بيرسي_ميتاداتا_دريفير_ميتاداتا_دريفير_ميتا_بيانات": "percy.metadata.driver_metadata.DriverMetaData",
    "بيرسي_ميتاداتا_ميتاداتا_ريسولفير_ميتاداتا_ريسولفير": "percy.metadata.metadata_resolver.MetadataResolver",
    "بيرسي_ميتاداتا_ميتاداتا_ريسولفير_ميتاداتا_ريسولفير_ريسولف": "percy.metadata.metadata_resolver.MetadataResolver.resolve",
    "بيرسي_ميتاداتا_ميتاداتا_ميتاداتا": "percy.metadata.metadata.Metadata",
    "بيرسي_ميتاداتا_ميتاداتا_ميتاداتا_جلب_ديفيك_معلومات": "percy.metadata.metadata.Metadata.get_device_info",
    "بيرسي_ميتاداتا_ميتاداتا_ميتاداتا_جلب_ورينتاتيون": "percy.metadata.metadata.Metadata.get_orientation",
    "بيرسي_ميتاداتا_ميتاداتا_ميتاداتا_قيمة_فروم_ديفيسيس_معلومات": "percy.metadata.metadata.Metadata.value_from_devices_info",
    "بيرسي_ميتاداتا_ميتاداتا_ميتاداتا_يكسيكوت_سكريبت": "percy.metadata.metadata.Metadata.execute_script",
    "بيرسي_ميتاداتا_يوس_ميتاداتا_IOS_ميتاداتا": "percy.metadata.ios_metadata.IOSMetadata",
    "بيرسي_ميتاداتا_يوس_ميتاداتا_IOS_ميتاداتا_جلب_نافذة_حجم": "percy.metadata.ios_metadata.IOSMetadata.get_window_size",
    "بيرسي_يرورس_CLI_استثناء": "percy.errors.CLIException",
    "بيرسي_يرورس_أساس_استثناء": "percy.errors.BaseException",
    "بيرسي_يرورس_بلاتفورم_نوت_سوبورتيد": "percy.errors.PlatformNotSupported",
    "بيرسي_يرورس_دريفير_نوت_سوبورتيد": "percy.errors.DriverNotSupported",
    "بيرسي_يرورس_ونسوبورتيد_ديفيك": "percy.errors.UnsupportedDevice",
    "بيرسي_يرورس_ونكنون_بروفيدير": "percy.errors.UnknownProvider",
    "بيرسي_ينفيرونمينت_ينفيرونمينت": "percy.environment.Environment",
}

PERCY_APPIUM_APP_CONSTS = {
    "بيرسي_كومون_LABEL": "percy.common.LABEL",
    "بيرسي_كومون_PERCY_DEBUG": "percy.common.PERCY_DEBUG",
    "بيرسي_ليب_بيرسي_اوتومات_كونسيدير_يليمينت_ALT_KEY": "percy.lib.percy_automate.CONSIDER_ELEMENT_ALT_KEY",
    "بيرسي_ليب_بيرسي_اوتومات_كونسيدير_يليمينت_KEY": "percy.lib.percy_automate.CONSIDER_ELEMENT_KEY",
    "بيرسي_ليب_بيرسي_اوتومات_يجنور_يليمينت_ALT_KEY": "percy.lib.percy_automate.IGNORE_ELEMENT_ALT_KEY",
    "بيرسي_ليب_بيرسي_اوتومات_يجنور_يليمينت_KEY": "percy.lib.percy_automate.IGNORE_ELEMENT_KEY",
    "بيرسي_ليب_بيرسي_خيارات_بيرسي_خيارات_يجنور_يرورس": "percy.lib.percy_options.PercyOptions.IGNORE_ERRORS",
    "بيرسي_ليب_بيرسي_خيارات_بيرسي_خيارات_ينابليد": "percy.lib.percy_options.PercyOptions.ENABLED",
    "بيرسي_ليب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_CACHE_مهلة": "percy.lib.cache.Cache.CACHE_TIMEOUT",
    "بيرسي_ليب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مهلة_KEY": "percy.lib.cache.Cache.TIMEOUT_KEY",
    "بيرسي_ليب_كلي_غلاف_PERCY_CLI_API": "percy.lib.cli_wrapper.PERCY_CLI_API",
    "بيرسي_ينفيرونمينت_SDK_فيرسيون": "percy.environment.SDK_VERSION",
    "بيرسي_ينفيرونمينت_ابيوم_فيرسيون": "percy.environment.APPIUM_VERSION",
}

IMPORT_MODULES = ['percy', 'percy.common', 'percy.environment', 'percy.errors', 'percy.lib.app_percy', 'percy.lib.cache', 'percy.lib.cli_wrapper', 'percy.lib.ignore_region', 'percy.lib.percy_automate', 'percy.lib.percy_options', 'percy.lib.region', 'percy.lib.tile', 'percy.metadata.android_metadata', 'percy.metadata.driver_metadata', 'percy.metadata.ios_metadata', 'percy.metadata.metadata', 'percy.metadata.metadata_resolver', 'percy.providers.app_automate', 'percy.providers.generic_provider', 'percy.providers.provider_resolver', 'percy.screenshot']
IMPORT_CHECK = r"(?<![\w.])(?:percy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERCY_APPIUM_APP_HELP = [
    "# percy_appium_app - مكتبة percy للغة APL",
]

_PERCY_APPIUM_APP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _percy_appium_app_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERCY_APPIUM_APP_CONSTS:
        return PERCY_APPIUM_APP_CONSTS[word]
    if word in PERCY_APPIUM_APP_FUNCS:
        return PERCY_APPIUM_APP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERCY_APPIUM_APP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERCY_APPIUM_APP_TOKEN.sub(_percy_appium_app_replace, text)
