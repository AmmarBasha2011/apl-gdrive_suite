"""مولّد تلقائياً — مكتبة gdrive_suite لـ APL.

مكتبة gdrive_suite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gdrive_suite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GDRIVE_SUITE_FUNCS = {
    "جدريف_سويت_جدريف_يكسيبتيونس_API_خطأ": "gdrive_suite.gdrive_exceptions.APIError",
    "جدريف_سويت_جدريف_يكسيبتيونس_G_دريف_اوث_خطأ": "gdrive_suite.gdrive_exceptions.GDriveAuthError",
    "جدريف_سويت_جدريف_يكسيبتيونس_G_دريف_سويت_خطأ": "gdrive_suite.gdrive_exceptions.GDriveSuiteError",
    "جدريف_سويت_جدريف_يكسيبتيونس_كريدينتيالس_نوت_فاوند_خطأ": "gdrive_suite.gdrive_exceptions.CredentialsNotFoundError",
    "جدريف_سويت_دريف_جدريف_كلينت_G_دريف_كلينت": "gdrive_suite.drive.gdrive_client.GDriveClient",
    "جدريف_سويت_دريف_جدريف_كلينت_G_دريف_كلينت_جد_فولدير_يد_حسب_مسار": "gdrive_suite.drive.gdrive_client.GDriveClient.find_folder_id_by_path",
    "جدريف_سويت_دريف_جدريف_كلينت_G_دريف_كلينت_دونلود_ملف": "gdrive_suite.drive.gdrive_client.GDriveClient.download_file",
    "جدريف_سويت_دريف_جدريف_كلينت_G_دريف_كلينت_ريتريف_شيت_بيانات": "gdrive_suite.drive.gdrive_client.GDriveClient.retrieve_sheet_data",
    "جدريف_سويت_دريف_جدريف_كلينت_G_دريف_كلينت_ريتريف_ملف_كونتينت": "gdrive_suite.drive.gdrive_client.GDriveClient.retrieve_file_content",
    "جدريف_سويت_دريف_جدريف_كلينت_G_دريف_كلينت_قائمة_فيليس": "gdrive_suite.drive.gdrive_client.GDriveClient.list_files",
    "جدريف_سويت_دريف_جدريف_كلينت_G_دريف_كلينت_وبلود_ملف": "gdrive_suite.drive.gdrive_client.GDriveClient.upload_file",
    "جدريف_سويت_دريف_جدريف_كلينت_إعداد_G_دريف_كلينت_إعداد": "gdrive_suite.drive.gdrive_client_config.GDriveClientConfig",
    "جدريف_سويت_دريف_جدريف_كلينت_إعداد_G_دريف_كلينت_إعداد_جلب_كريدينتيالس": "gdrive_suite.drive.gdrive_client_config.GDriveClientConfig.get_credentials",
    "جدريف_سويت_دريف_جدريف_كلينت_إعداد_جلب_دريف_كلينت_إعداد": "gdrive_suite.drive.gdrive_client_config.get_drive_client_config",
    "جدريف_سويت_كونتيكست_موديلس_G_دريف_سيتينجس": "gdrive_suite.context.models.GDriveSettings",
    "جدريف_سويت_كونتيكست_موديلس_دونلود_تارجيت": "gdrive_suite.context.models.DownloadTarget",
}

GDRIVE_SUITE_CONSTS = {
}

IMPORT_MODULES = ['gdrive_suite', 'gdrive_suite.context.models', 'gdrive_suite.drive.gdrive_client', 'gdrive_suite.drive.gdrive_client_config', 'gdrive_suite.gdrive_exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:gdrive_suite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GDRIVE_SUITE_HELP = [
    "# gdrive_suite - مكتبة gdrive_suite للغة APL",
]

_GDRIVE_SUITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gdrive_suite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GDRIVE_SUITE_CONSTS:
        return GDRIVE_SUITE_CONSTS[word]
    if word in GDRIVE_SUITE_FUNCS:
        return GDRIVE_SUITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GDRIVE_SUITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GDRIVE_SUITE_TOKEN.sub(_gdrive_suite_replace, text)
