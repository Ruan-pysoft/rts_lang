from dataclasses import dataclass
from enum import Enum
from typing import Union


class Primitive(Enum):
    INT = 0
    BOOL = 1


@dataclass
class List:
    lst: list["Type"]


@dataclass
class Transform:
    before: "Type"
    after: "Type"


@dataclass
class Generic(str):
    name: str


@dataclass
class MetaType:
    typ: "Type"


Type = Union[Primitive, List, Transform, Generic, MetaType]
