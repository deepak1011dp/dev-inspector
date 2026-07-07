def human_readable_size(size: float, unit: str = "B") -> str:
    """
    Convert a size into a human readable string.

    Supported units:
    - B
    - KB
    - MB
    """

    units = ["B", "KB", "MB", "GB", "TB", "PB"]

    if unit not in units:
        raise ValueError(f"Unsupported unit: {unit}")

    value = float(size)

    start = units.index(unit)

    for current_unit in units[start:]:
        if value < 1024:
            return f"{value:.2f} {current_unit}"
        value /= 1024

    return f"{value:.2f} PB"