"""Infix → Postfix converter and Postfix evaluator.
- Uses Stack ADT from stack.py (Adapter Pattern). Falls back to internal stack if missing.
Public API:
  ExpressionConverter.infix_to_postfix(expr: str) -> list[str]
  ExpressionConverter.evaluate_postfix(postfix: list[str]|str, variables: dict[str, float]|None) -> float
Supported operators: + - * / % ^  (with ^ right-associative), parentheses, and unary minus.
"""
from __future__ import annotations
from typing import Iterable, Iterator, List, Dict, Optional, Union
import math, re

try:
    from stack import Stack as _ProvidedStack  # type: ignore
    StackBase = _ProvidedStack
except Exception:
    class StackBase:
        def __init__(self) -> None: self._d=[]
        def push(self,x): self._d.append(x)
        def pop(self):
            if not self._d: raise IndexError("pop from empty stack")
            return self._d.pop()
        def peek(self):
            if not self._d: raise IndexError("peek from empty stack")
            return self._d[-1]
        def is_empty(self): return not self._d
        def __len__(self): return len(self._d)

Token = str
_OPERATORS = {"+","-","*","/","%","^"}
_LEFT_ASSOC = {"+","-","*","/","%"}
_RIGHT_ASSOC = {"^"}
_PRECEDENCE = {"^":4, "*":3, "/":3, "%":3, "+":2, "-":2}

def _PREC(tok:str)->int: return _PRECEDENCE.get(tok,-1)
def _PREC_GT(a:str,b:str)->bool: return _PREC(a)>_PREC(b)
def _PREC_GE(a:str,b:str)->bool: return _PREC(a)>=_PREC(b)

class ExpressionConverter:
    def __init__(self)->None:
        self._op_stack: StackBase = StackBase()

    def infix_to_postfix(self, expr: str) -> List[Token]:
        self._op_stack = StackBase()
        out: List[Token] = []
        prev: Optional[Token] = None
        for tok in self._tokenize(expr):
            if self._is_number(tok) or self._is_identifier(tok):
                out.append(tok)
            elif tok in _OPERATORS:
                if tok == "-" and self._is_unary(prev):
                    out.append("0")
                while (not self._op_stack.is_empty()
                       and (top := self._op_stack.peek()) in _OPERATORS
                       and (((tok in _LEFT_ASSOC) and _PREC_GE(top, tok)) or
                            ((tok in _RIGHT_ASSOC) and _PREC_GT(top, tok)))):
                    out.append(self._op_stack.pop())
                self._op_stack.push(tok)
            elif tok == "(":
                self._op_stack.push(tok)
            elif tok == ")":
                while not self._op_stack.is_empty() and self._op_stack.peek() != "(":
                    out.append(self._op_stack.pop())
                if self._op_stack.is_empty():
                    raise ValueError("Mismatched parentheses: no matching '('")
                self._op_stack.pop()
            else:
                raise ValueError(f"Unknown token: {tok}")
            prev = tok
        while not self._op_stack.is_empty():
            top = self._op_stack.pop()
            if top in ("(",")"): raise ValueError("Mismatched parentheses at end")
            out.append(top)
        return out

    def evaluate_postfix(self, postfix: Union[str, Iterable[Token]],
                         variables: Optional[Dict[str, Union[int,float]]] = None) -> float:
        variables = variables or {}
        vals = StackBase()
        tokens = postfix.split() if isinstance(postfix,str) else list(postfix)
        for tok in tokens:
            if self._is_number(tok):
                vals.push(float(tok))
            elif self._is_identifier(tok):
                if tok not in variables:
                    raise ValueError(f"Unbound variable: {tok}")
                vals.push(float(variables[tok]))
            elif tok in _OPERATORS:
                try:
                    b = float(vals.pop()); a = float(vals.pop())
                except IndexError:
                    raise ValueError("Malformed postfix: insufficient operands") from None
                vals.push(self._apply(tok,a,b))
            elif tok.strip()=="":
                continue
            else:
                raise ValueError(f"Unknown token: {tok}")
        if len(vals)!=1:
            raise ValueError("Malformed postfix: leftover operands/operators")
        return float(vals.pop())

    @staticmethod
    def _tokenize(expr: str) -> Iterator[Token]:
        pat = (r"(?P<NUMBER>   \d*\.\d+|\d+\.\d*|\d+)"
               r"|(?P<ID>       [A-Za-z_]\w*)"
               r"|(?P<OP>       [\+\-\*/%\^])"
               r"|(?P<LPAREN>   \()"
               r"|(?P<RPAREN>   \))"
               r"|(?P<SPACE>    \s+)"
               r"|(?P<OTHER>    .)")
        regex = re.compile(pat, re.VERBOSE)
        for m in regex.finditer(expr):
            kind = m.lastgroup; text = m.group()
            if kind == "SPACE": continue
            if kind == "OTHER": raise ValueError(f"Illegal character: {text!r}")
            yield text

    @staticmethod
    def _is_number(tok: Token) -> bool:
        try:
            float(tok); return True
        except ValueError:
            return False

    @staticmethod
    def _is_identifier(tok: Token) -> bool:
        return bool(re.fullmatch(r"[A-Za-z_]\w*", tok))

    @staticmethod
    def _is_unary(prev: Optional[Token]) -> bool:
        return prev is None or prev in _OPERATORS or prev == "("

    @staticmethod
    def _apply(op:str,a:float,b:float)->float:
        if op=="+": return a+b
        if op=="-": return a-b
        if op=="*": return a*b
        if op=="/": 
            if b==0: raise ZeroDivisionError("division by zero")
            return a/b
        if op=="%": 
            if b==0: raise ZeroDivisionError("modulo by zero")
            return a%b
        if op=="^": return math.pow(a,b)
        raise ValueError(f"Unsupported operator: {op}")
