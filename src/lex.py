from collections.abc import Iterator
from dataclasses import dataclass, replace
from typing import Self


@dataclass
class Pos:
    pos: int = 0
    line: int = 1
    line_pos: int = 1

    def advance(self, c: str):
        self.pos += 1
        self.line_pos += 1
        if c == '\n':
            self.line += 1
            self.line_pos = 1

    def copy(self) -> Self:
        return replace(self)


class Token:
    def __init__(self, src: str, pos: Pos, len: int):
        self.tok: str = src[pos.pos:pos.pos+len]
        self.pos: Pos = pos
        self.len: int = len

    def __str__(self) -> str:
        return self.tok

    def __repr__(self) -> str:
        return f"tok@{self.pos.line}:{self.pos.line_pos}({self.tok!r})"


def is_special(c: str) -> bool:
    return c in "()[]$"


def tokenize(src: str) -> Iterator[Token]:
    pos: Pos = Pos()

    while pos.pos < len(src):
        while pos.pos < len(src) and (c := src[pos.pos]).isspace():
            pos.advance(c)

        if pos.pos >= len(src):
            break

        if is_special(c := src[pos.pos]):
            yield Token(src, pos.copy(), 1)
            pos.advance(c)
        else:
            start: Pos = pos.copy()
            while pos.pos < len(src) and not (c := src[pos.pos]).isspace() \
                    and not is_special(c):
                pos.advance(c)
            yield Token(src, start, pos.pos - start.pos)
