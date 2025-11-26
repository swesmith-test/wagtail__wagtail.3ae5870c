from django.conf import settings

from wagtail.contrib.redirects.base_formats import DEFAULT_FORMATS
from wagtail.contrib.redirects.tmp_storages import CacheStorage, TempFolderStorage


def write_to_file_storage(import_file, input_format):
    FileStorage = get_file_storage()
    file_storage = FileStorage()

    data = b""
    for chunk in import_file.chunks():
        data += chunk

    file_storage.save(data, input_format.get_read_mode())
    return file_storage


def get_supported_extensions():
    return tuple(x.__name__.lower() for x in get_import_formats())


def get_format_cls_by_extension(extension):
    formats = get_import_formats()

    available_formats = [x for x in formats if x.__name__ == extension.upper()]

    if not available_formats:
        return None

    return available_formats[0]


def get_import_formats():
    return DEFAULT_FORMATS


def get_file_storage():
    """TODO: Implement this function"""
    from django.utils.module_loading import import_string

    storage_setting = getattr(settings, "WAGTAIL_REDIRECTS_FILE_STORAGE", None)

    if not storage_setting:
        return TempFolderStorage

    # If it's already a callable/class, return it directly
    if callable(storage_setting):
        return storage_setting

    # If it's a string, try to interpret it
    if isinstance(storage_setting, str):
        lowered = storage_setting.lower()

        # common keyword for cache storage
        if lowered == "cache" or lowered == "cachestorage":
            return CacheStorage

        # common keywords for temp folder storage
        if lowered in ("temp", "tempfolder", "tempfolderstorage", "temp_folder_storage"):
            return TempFolderStorage

        # assume it's a dotted path to import
        try:
            imported = import_string(storage_setting)
            if callable(imported):
                return imported
        except Exception:
            # Fall through to default if import fails
            pass

    # Fallback default
    return TempFolderStorage


class RedirectsCacheStorage(CacheStorage):
    CACHE_PREFIX = "wagtail-redirects-"
