from lex import tokenize
from parse import parse

src: str = """
[rot rot] ('a 'b 'c) ('c 'a 'b) -> : unrot =
[
  0 1 (int int) :
  [rot 0 > swp pop] (int int int) (int int int bool) -> :
  [unrot dup rot +] (int int int) (int int int) -> :
  while
  (int int int) :
  swp pop swp pop
] int int -> : fib =
10 fib
"""


def main():
    for ast in parse(tokenize(src)):
        print(ast)


if __name__ == "__main__":
    main()
