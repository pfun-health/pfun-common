from typing import Type, TypeVar

StringEnumType = TypeVar("StringEnumType", bound="StringEnum")


class StringEnum:
    def __class_getitem__(cls, item: str) -> str:
        return getattr(cls, item.upper())
