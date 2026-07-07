from shutil import disk_usage


def get_disk_usage(path="/"):
    """
    Return total, used and free disk space in bytes.
    """

    usage = disk_usage(path)

    return {
        "total": usage.total,
        "used": usage.used,
        "free": usage.free,
    }
