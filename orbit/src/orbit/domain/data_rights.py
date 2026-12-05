from enum import StrEnum


class DataUseClass(StrEnum):
    INTERNAL_RESEARCH = "internal_research"
    COMMERCIAL_DISPLAY = "commercial_display"
    REDISTRIBUTION = "redistribution"
    UNKNOWN = "unknown"
    BLOCKED = "blocked"


class DataRightsError(PermissionError):
    pass


def assert_customer_display_allowed(use_class: DataUseClass) -> None:
    """Fail closed unless the provider license explicitly permits customer display."""
    if use_class not in {DataUseClass.COMMERCIAL_DISPLAY, DataUseClass.REDISTRIBUTION}:
        raise DataRightsError(
            f"Customer-facing display blocked for data-use class: {use_class.value}"
        )


def assert_redistribution_allowed(use_class: DataUseClass) -> None:
    """Redistribution requires an explicit redistribution permission."""
    if use_class is not DataUseClass.REDISTRIBUTION:
        raise DataRightsError(
            f"Redistribution blocked for data-use class: {use_class.value}"
        )
