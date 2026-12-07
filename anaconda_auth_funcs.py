"""مولّد تلقائياً — مكتبة anaconda_auth لـ APL.

مكتبة anaconda_auth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anaconda_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANACONDA_AUTH_FUNCS = {
    "اناكوندا_اوث_إعداد_افتح_ID_كونفيجوراتيون": "anaconda_auth.config.OpenIDConfiguration",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_إعداد": "anaconda_auth.config.AnacondaAuthConfig",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_إعداد_سيتينجس_كوستوميس_ساورسيس": "anaconda_auth.config.AnacondaAuthConfig.settings_customise_sources",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_إعداد_موديل_بوست_ينيت": "anaconda_auth.config.AnacondaAuthConfig.model_post_init",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيت": "anaconda_auth.config.AnacondaAuthSite",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيت_او_توكين": "anaconda_auth.config.AnacondaAuthSite.aau_token",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيت_دومين_فاليداتور": "anaconda_auth.config.AnacondaAuthSite.domain_validator",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيت_ضبط_سيت_اسم_يف_لاشيء": "anaconda_auth.config.AnacondaAuthSite.set_site_name_if_none",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيت_فاليدات_سل_فيريفي": "anaconda_auth.config.AnacondaAuthSite.validate_ssl_verify",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيت_موديل_بوست_ينيت": "anaconda_auth.config.AnacondaAuthSite.model_post_init",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيت_يكسباند_كيرينج_مسار": "anaconda_auth.config.AnacondaAuthSite.expand_keyring_path",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيت_ينف_ماناجير_فيرسيون_كومباريسون": "anaconda_auth.config.AnacondaAuthSite.env_manager_version_comparison",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيتيس_إعداد": "anaconda_auth.config.AnacondaAuthSitesConfig",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيتيس_إعداد_أضف": "anaconda_auth.config.AnacondaAuthSitesConfig.add",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيتيس_إعداد_احذف": "anaconda_auth.config.AnacondaAuthSitesConfig.remove",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيتيس_إعداد_حمّل_سيت": "anaconda_auth.config.AnacondaAuthSitesConfig.load_site",
    "اناكوندا_اوث_إعداد_اناكوندا_اوث_سيتيس_إعداد_كل_سيتيس": "anaconda_auth.config.AnacondaAuthSitesConfig.all_sites",
    "اناكوندا_اوث_إعداد_اناكوندا_سيت_سيتينجس_ساورك": "anaconda_auth.config.AnacondaSiteSettingsSource",
    "اناكوندا_اوث_إعداد_اناكوندا_سيتينجس_ساورك": "anaconda_auth.config.AnacondaSettingsSource",
    "اناكوندا_اوث_إعداد_اناكوندا_سيتينجس_ساورك_جلب_فيلد_قيمة": "anaconda_auth.config.AnacondaSettingsSource.get_field_value",
    "اناكوندا_اوث_إعداد_اناكوندا_كلاود_إعداد": "anaconda_auth.config.AnacondaCloudConfig",
    "اناكوندا_اوث_إعداد_اناكوندا_كلاود_إعداد_موديل_بوست_ينيت": "anaconda_auth.config.AnacondaCloudConfig.model_post_init",
    "اناكوندا_اوث_إعداد_اناكوندا_كلاود_سيتينجس_ساورك": "anaconda_auth.config.AnacondaCloudSettingsSource",
    "اناكوندا_اوث_إعداد_سيتيس": "anaconda_auth.config.Sites",
    "اناكوندا_اوث_إعداد_سيتيس_عناصر": "anaconda_auth.config.Sites.items",
    "اناكوندا_اوث_إعداد_سيتيس_قيم": "anaconda_auth.config.Sites.values",
    "اناكوندا_اوث_إعداد_سيتيس_مفاتيح": "anaconda_auth.config.Sites.keys",
    "اناكوندا_اوث_إعداد_كوندا_كونتيكست_سيتينجس_ساورك": "anaconda_auth.config.CondaContextSettingsSource",
    "اناكوندا_اوث_ادابتيرس_HTTP_ادابتير": "anaconda_auth.adapters.HTTPAdapter",
    "اناكوندا_اوث_اسينك_كلينت_اسينك_أساس_كلينت": "anaconda_auth.async_client.AsyncBaseClient",
    "اناكوندا_اوث_اسينك_كلينت_اسينك_أساس_كلينت_اكاونت": "anaconda_auth.async_client.AsyncBaseClient.account",
    "اناكوندا_اوث_اسينك_كلينت_اسينك_أساس_كلينت_ريكويست": "anaconda_auth.async_client.AsyncBaseClient.request",
    "اناكوندا_اوث_اكتيونس_جلب_ابي_مفتاح": "anaconda_auth.actions.get_api_key",
    "اناكوندا_اوث_اكتيونس_ريفريش_اكسيس_توكين": "anaconda_auth.actions.refresh_access_token",
    "اناكوندا_اوث_اكتيونس_ريكويست_اكسيس_توكين": "anaconda_auth.actions.request_access_token",
    "اناكوندا_اوث_اكتيونس_لوجاوت": "anaconda_auth.actions.logout",
    "اناكوندا_اوث_اكتيونس_لوجين": "anaconda_auth.actions.login",
    "اناكوندا_اوث_اكتيونس_ماك_اوث_كود_ريكويست_ورل": "anaconda_auth.actions.make_auth_code_request_url",
    "اناكوندا_اوث_اكتيونس_هل_لوجيد_ين": "anaconda_auth.actions.is_logged_in",
    "اناكوندا_اوث_توكين_إعداد_كيرينج": "anaconda_auth.token.ConfigKeyring",
    "اناكوندا_اوث_توكين_إعداد_كيرينج_احذف_باسورد": "anaconda_auth.token.ConfigKeyring.delete_password",
    "اناكوندا_اوث_توكين_إعداد_كيرينج_ضبط_باسورد": "anaconda_auth.token.ConfigKeyring.set_password",
    "اناكوندا_اوث_توكين_اناكوندا_كيرينج": "anaconda_auth.token.AnacondaKeyring",
    "اناكوندا_اوث_توكين_اناكوندا_كيرينج_احذف_باسورد": "anaconda_auth.token.AnacondaKeyring.delete_password",
    "اناكوندا_اوث_توكين_اناكوندا_كيرينج_جلب_باسورد": "anaconda_auth.token.AnacondaKeyring.get_password",
    "اناكوندا_اوث_توكين_اناكوندا_كيرينج_ضبط_باسورد": "anaconda_auth.token.AnacondaKeyring.set_password",
    "اناكوندا_اوث_توكين_توكين_معلومات": "anaconda_auth.token.TokenInfo",
    "اناكوندا_اوث_توكين_توكين_معلومات_احذف": "anaconda_auth.token.TokenInfo.delete",
    "اناكوندا_اوث_توكين_توكين_معلومات_احذف_ريبو_توكين": "anaconda_auth.token.TokenInfo.delete_repo_token",
    "اناكوندا_اوث_توكين_توكين_معلومات_احذف_كل_ريبو_توكين": "anaconda_auth.token.TokenInfo.delete_all_repo_token",
    "اناكوندا_اوث_توكين_توكين_معلومات_جلب_اكسيس_توكين": "anaconda_auth.token.TokenInfo.get_access_token",
    "اناكوندا_اوث_توكين_توكين_معلومات_جلب_ريبو_توكين": "anaconda_auth.token.TokenInfo.get_repo_token",
    "اناكوندا_اوث_توكين_توكين_معلومات_حمّل": "anaconda_auth.token.TokenInfo.load",
    "اناكوندا_اوث_توكين_توكين_معلومات_ساف": "anaconda_auth.token.TokenInfo.save",
    "اناكوندا_اوث_توكين_توكين_معلومات_ضبط_ريبو_توكين": "anaconda_auth.token.TokenInfo.set_repo_token",
    "اناكوندا_اوث_توكين_ريبو_توكين": "anaconda_auth.token.RepoToken",
    "اناكوندا_اوث_توكين_نافيجاتور_فالباك": "anaconda_auth.token.NavigatorFallback",
    "اناكوندا_اوث_توكين_نافيجاتور_فالباك_احذف_باسورد": "anaconda_auth.token.NavigatorFallback.delete_password",
    "اناكوندا_اوث_توكين_نافيجاتور_فالباك_جلب_باسورد": "anaconda_auth.token.NavigatorFallback.get_password",
    "اناكوندا_اوث_توكين_نافيجاتور_فالباك_ضبط_باسورد": "anaconda_auth.token.NavigatorFallback.set_password",
    "اناكوندا_اوث_ديفيك_فلو_ديفيك_اوثوريزاتيون_ريسبونس": "anaconda_auth.device_flow.DeviceAuthorizationResponse",
    "اناكوندا_اوث_ديفيك_فلو_ديفيك_كود_فلو": "anaconda_auth.device_flow.DeviceCodeFlow",
    "اناكوندا_اوث_ديفيك_فلو_ديفيك_كود_فلو_بول_فور_توكين": "anaconda_auth.device_flow.DeviceCodeFlow.poll_for_token",
    "اناكوندا_اوث_ديفيك_فلو_ديفيك_كود_فلو_ينيتيات_ديفيك_اوثوريزاتيون": "anaconda_auth.device_flow.DeviceCodeFlow.initiate_device_authorization",
    "اناكوندا_اوث_ريبو_احذف_توكين": "anaconda_auth.repo.remove_token",
    "اناكوندا_اوث_ريبو_توكين_إنشاء_ريسبونس": "anaconda_auth.repo.TokenCreateResponse",
    "اناكوندا_اوث_ريبو_توكين_معلومات_ريسبونس": "anaconda_auth.repo.TokenInfoResponse",
    "اناكوندا_اوث_ريبو_ريبو_API_كلينت": "anaconda_auth.repo.RepoAPIClient",
    "اناكوندا_اوث_ريبو_ريبو_API_كلينت_جلب_بوسينيس_ورجانيزاتيونس_فور_وسير": "anaconda_auth.repo.RepoAPIClient.get_business_organizations_for_user",
    "اناكوندا_اوث_ريبو_ريبو_API_كلينت_جلب_ورجانيزاتيونس_فور_وسير": "anaconda_auth.repo.RepoAPIClient.get_organizations_for_user",
    "اناكوندا_اوث_ريبو_ريبو_API_كلينت_يسوي_جديد_توكين": "anaconda_auth.repo.RepoAPIClient.issue_new_token",
    "اناكوندا_اوث_ريبو_سوبسكريبتيون_بيانات": "anaconda_auth.repo.SubscriptionData",
    "اناكوندا_اوث_ريبو_ضبط_توكين": "anaconda_auth.repo.set_token",
    "اناكوندا_اوث_ريبو_قائمة_توكينس": "anaconda_auth.repo.list_tokens",
    "اناكوندا_اوث_ريبو_كونفيجور_كوندا": "anaconda_auth.repo.configure_conda",
    "اناكوندا_اوث_ريبو_مين": "anaconda_auth.repo.main",
    "اناكوندا_اوث_ريبو_ورجانيزاتيون_بيانات": "anaconda_auth.repo.OrganizationData",
    "اناكوندا_اوث_ريبو_ونينستال_توكين": "anaconda_auth.repo.uninstall_token",
    "اناكوندا_اوث_ريبو_ينستال_توكين": "anaconda_auth.repo.install_token",
    "اناكوندا_اوث_كلي_اوث_لوجاوت": "anaconda_auth.cli.auth_logout",
    "اناكوندا_اوث_كلي_اوث_لوجين": "anaconda_auth.cli.auth_login",
    "اناكوندا_اوث_كلي_اوث_معلومات": "anaconda_auth.cli.auth_info",
    "اناكوندا_اوث_كلي_اوث_مفتاح": "anaconda_auth.cli.auth_key",
    "اناكوندا_اوث_كلي_توكين_منتهي": "anaconda_auth.cli.token_expired",
    "اناكوندا_اوث_كلي_سيتيس_احذف": "anaconda_auth.cli.sites_remove",
    "اناكوندا_اوث_كلي_سيتيس_شو": "anaconda_auth.cli.sites_show",
    "اناكوندا_اوث_كلي_سيتيس_قائمة": "anaconda_auth.cli.sites_list",
    "اناكوندا_اوث_كلي_لوجين_ريكويريد": "anaconda_auth.cli.login_required",
    "اناكوندا_اوث_كلي_مين": "anaconda_auth.cli.main",
    "اناكوندا_اوث_كلي_هتب_خطأ": "anaconda_auth.cli.http_error",
    "اناكوندا_اوث_كلينت_أساس_كلينت": "anaconda_auth.client.BaseClient",
    "اناكوندا_اوث_كلينت_أساس_كلينت_افاتار": "anaconda_auth.client.BaseClient.avatar",
    "اناكوندا_اوث_كلينت_أساس_كلينت_اكاونت": "anaconda_auth.client.BaseClient.account",
    "اناكوندا_اوث_كلينت_أساس_كلينت_بريبار_ريكويست": "anaconda_auth.client.BaseClient.prepare_request",
    "اناكوندا_اوث_كلينت_أساس_كلينت_ريكويست": "anaconda_auth.client.BaseClient.request",
    "اناكوندا_اوث_كلينت_أساس_كلينت_كونفيجور_سل": "anaconda_auth.client.BaseClient.configure_ssl",
    "اناكوندا_اوث_كلينت_أساس_كلينت_ورلجوين": "anaconda_auth.client.BaseClient.urljoin",
    "اناكوندا_اوث_كلينت_بيرير_اوث": "anaconda_auth.client.BearerAuth",
    "اناكوندا_اوث_كلينت_كلينت_فاكتوري": "anaconda_auth.client.client_factory",
    "اناكوندا_اوث_كلينت_لوجين_ريكويريد": "anaconda_auth.client.login_required",
    "اناكوندا_اوث_هاندليرس_اوث_كود_ريديريكت_ريكويست_هاندلير": "anaconda_auth.handlers.AuthCodeRedirectRequestHandler",
    "اناكوندا_اوث_هاندليرس_اوث_كود_ريديريكت_ريكويست_هاندلير_دو_GET": "anaconda_auth.handlers.AuthCodeRedirectRequestHandler.do_GET",
    "اناكوندا_اوث_هاندليرس_اوث_كود_ريديريكت_ريكويست_هاندلير_سجل_ميساج": "anaconda_auth.handlers.AuthCodeRedirectRequestHandler.log_message",
    "اناكوندا_اوث_هاندليرس_اوث_كود_ريديريكت_سيرفير": "anaconda_auth.handlers.AuthCodeRedirectServer",
    "اناكوندا_اوث_هاندليرس_اوث_كود_ريديريكت_سيرفير_فينيش_ريكويست": "anaconda_auth.handlers.AuthCodeRedirectServer.finish_request",
    "اناكوندا_اوث_هاندليرس_شوتدون_كل_سيرفيرس": "anaconda_auth.handlers.shutdown_all_servers",
    "اناكوندا_اوث_هاندليرس_كابتور_اوث_كود": "anaconda_auth.handlers.capture_auth_code",
    "اناكوندا_اوث_هاندليرس_نتيجة": "anaconda_auth.handlers.Result",
    "اناكوندا_اوث_وتيلس_جلب_هوستنام": "anaconda_auth.utils.get_hostname",
    "اناكوندا_اوث_وتيلس_هاش_نص": "anaconda_auth.utils.hash_string",
    "اناكوندا_اوث_يكسيبتيونس_اوثينتيكاتيون_خطأ": "anaconda_auth.exceptions.AuthenticationError",
    "اناكوندا_اوث_يكسيبتيونس_توكين_منتهي_خطأ": "anaconda_auth.exceptions.TokenExpiredError",
    "اناكوندا_اوث_يكسيبتيونس_توكين_نوت_فاوند_خطأ": "anaconda_auth.exceptions.TokenNotFoundError",
    "اناكوندا_اوث_يكسيبتيونس_ديفيك_فلو_خطأ": "anaconda_auth.exceptions.DeviceFlowError",
    "اناكوندا_اوث_يكسيبتيونس_ديفيك_فلو_دينيد": "anaconda_auth.exceptions.DeviceFlowDenied",
    "اناكوندا_اوث_يكسيبتيونس_ديفيك_فلو_مهلة": "anaconda_auth.exceptions.DeviceFlowTimeout",
    "اناكوندا_اوث_يكسيبتيونس_لوجين_ريكويريد_خطأ": "anaconda_auth.exceptions.LoginRequiredError",
    "اناكوندا_اوث_يكسيبتيونس_ونكنون_سيت_اسم": "anaconda_auth.exceptions.UnknownSiteName",
    "اناكوندا_اوث_يكسيبتيونس_ينفاليد_توكين_خطأ": "anaconda_auth.exceptions.InvalidTokenError",
    "اناكوندا_اوث_ينف_لوجير_تشيك_كلينت_توكين_ستاتوس": "anaconda_auth.env_logger.check_client_token_status",
    "اناكوندا_اوث_ينف_لوجير_جلب_ورجس_ويث_ينف_لوجير": "anaconda_auth.env_logger.get_orgs_with_env_logger",
    "اناكوندا_اوث_ينف_لوجير_فيتش_ورج_فيتوريس": "anaconda_auth.env_logger.fetch_org_features",
}

ANACONDA_AUTH_CONSTS = {
    "اناكوندا_اوث_ادابتيرس_TYPE_تشيكينج": "anaconda_auth.adapters.TYPE_CHECKING",
    "اناكوندا_اوث_توكين_TOKEN_INFO_فيرسيون": "anaconda_auth.token.TOKEN_INFO_VERSION",
    "اناكوندا_اوث_توكين_كيرينج_NAME": "anaconda_auth.token.KEYRING_NAME",
    "اناكوندا_اوث_كلي_CHECK_MARK": "anaconda_auth.cli.CHECK_MARK",
    "اناكوندا_اوث_كلي_ارجومينت_ERROR": "anaconda_auth.cli.ARGUMENT_ERROR",
    "اناكوندا_اوث_كلي_بروجرام_ERROR": "anaconda_auth.cli.PROGRAM_ERROR",
    "اناكوندا_اوث_كلي_سوكسيس": "anaconda_auth.cli.SUCCESS",
}

IMPORT_MODULES = ['anaconda_auth', 'anaconda_auth.actions', 'anaconda_auth.adapters', 'anaconda_auth.async_client', 'anaconda_auth.cli', 'anaconda_auth.client', 'anaconda_auth.config', 'anaconda_auth.device_flow', 'anaconda_auth.env_logger', 'anaconda_auth.exceptions', 'anaconda_auth.handlers', 'anaconda_auth.repo', 'anaconda_auth.token', 'anaconda_auth.utils']
IMPORT_CHECK = r"(?<![\w.])(?:anaconda_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANACONDA_AUTH_HELP = [
    "# anaconda_auth - مكتبة anaconda_auth للغة APL",
]

_ANACONDA_AUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anaconda_auth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANACONDA_AUTH_CONSTS:
        return ANACONDA_AUTH_CONSTS[word]
    if word in ANACONDA_AUTH_FUNCS:
        return ANACONDA_AUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANACONDA_AUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANACONDA_AUTH_TOKEN.sub(_anaconda_auth_replace, text)
