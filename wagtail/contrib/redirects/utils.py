from django.conf import settings

from wagtail.contrib.redirects.base_formats import DEFAULT_FORMATS
from wagtail.contrib.redirects.tmp_storages import CacheStorage, TempFolderStorage


def write_to_file_storage(import_file, input_format):
    """TODO: Implement this function"""
    # Determine extension from input_format which may be a class or a string
    if hasattr(input_format, "__name__"):
        extension = input_format.__name__.lower()
    else:
        extension = str(input_format).lower()

    # Determine filename to use in storage
    # If import_file has a name attribute, try to preserve it (but ensure extension)
    filename = getattr(import_file, "name", None)
    if filename:
        # Ensure filename has the correct extension
        if "." in filename:
            base = ".".join(filename.split(".")[:-1])
        else:
            base = filename
        filename = "{}.{}".format(base, extension)
    else:
        filename = "wagtail-redirects-import.{}".format(extension)

    # Instantiate storage
    storage_cls = get_file_storage()
    storage = storage_cls()

    # Read bytes/content from import_file
    content = None
    try:
        # If it's a Django UploadedFile or file-like with read()
        if hasattr(import_file, "read"):
            # Some UploadedFile implementations provide chunks(); prefer read()
            content = import_file.read()
        elif hasattr(import_file, "chunks"):
            # Fallback for chunked uploaded files
            chunks = []
            for chunk in import_file.chunks():
                chunks.append(chunk)
            content = b"".join(chunks)
        else:
            # If it's raw bytes or string
            if isinstance(import_file, bytes):
                content = import_file
            else:
                content = str(import_file).encode()
    except Exception:
        # Last resort: try converting to bytes
        try:
            content = bytes(import_file)
        except Exception as e:
            raise Exception("Could not read import_file content: {}".format(e))

    # Try a few common write/save method names on the storage
    # Prefer methods that accept (name, content)
    if hasattr(storage, "save"):
        # Some save implementations may expect a file-like object; provide bytes
        try:
            storage.save(filename, content)
            return storage, filename
        except TypeError:
            # Maybe save expects a File-like; try wrapping via io.BytesIO
            import io

            storage.save(filename, io.BytesIO(content))
            return storage, filename
    if hasattr(storage, "write"):
        # signature could be write(name, content) or write(content, extension)
        try:
            storage.write(filename, content)
            return storage, filename
        except TypeError:
            try:
                storage.write(content, extension)
                return storage, filename
            except TypeError:
                # try single-arg write(content)
                storage.write(content)
                return storage, filename
    if hasattr(storage, "set"):
        storage.set(filename, content)
        return storage, filename
    if hasattr(storage, "put"):
        storage.put(filename, content)
        return storage, filename

    raise Exception(
        "The selected file storage does not implement a supported write/save API."
    )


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
    file_storage = getattr(settings, "WAGTAIL_REDIRECTS_FILE_STORAGE", "tmp_file")
    if file_storage == "tmp_file":
        return TempFolderStorage
    if file_storage == "cache":
        return RedirectsCacheStorage

    raise Exception("Invalid file storage, must be either 'tmp_file' or 'cache'")


class RedirectsCacheStorage(CacheStorage):
    CACHE_PREFIX = "wagtail-redirects-"
