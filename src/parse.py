from collections.abc import Iterator, Iterable
from dataclasses import dataclass
from typing import Union

from lex import Token


@dataclass
class Ident:
    tok: Token


@dataclass
class Generic:
    tok: Token


@dataclass
class List:
    lst: list["Ast"]


@dataclass
class Block:
    lst: list["Ast"]


Ast = Union[Ident, Generic, List, Block]


def parseAst(tok: Token, toks: Iterable[Token]) -> Ast:
    if tok.tok == '(':
        return List(parseSeq(tok, toks, ')'))
    elif tok.tok == '[':
        return Block(parseSeq(tok, toks, ']'))
    elif tok.tok.startswith('\''):
        return Generic(tok)
    else:
        return Ident(tok)


def parseSeq(begin: Token, toks: Iterable[Token], end: str) -> list[Ast]:
    res: list[Ast] = []

    while True:
        try:
            tok: Token = next(toks)

            if tok.tok == end:
                return res
            else:
                res.append(parseAst(tok, toks))
        except StopIteration:
            raise ValueError(f"Unterminated list at token {begin!r}")


def parse(toks: Iterable[Token]) -> Iterator[Ast]:
    while True:
        try:
            yield parseAst(next(toks), toks)
        except StopIteration:
            return
