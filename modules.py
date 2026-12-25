"""Answers for the assistant. They work offline and are used by jarvis.py and assistant.py."""
import ast
import operator
import re
from datetime import datetime

HELP = "I can tell the time, tell the date, or calculate, for example: 12 * (3 + 4)"
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.USub: operator.neg}


def calculate(text):
    """Only numbers and + - * / are allowed, so no code can run."""
    def value(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](value(node.left), value(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](value(node.operand))
        raise ValueError("not a calculation")
    return value(ast.parse(text, mode="eval").body)


def answer(text):
    text = (text or "").strip().lower()
    if re.search(r"\btime\b", text):
        return datetime.now().strftime("It is %H:%M.")
    if re.search(r"\b(date|today|day)\b", text):
        return datetime.now().strftime("Today is %A, %d %B %Y.")
    if re.search(r"\d\s*[-+*/]", text):
        found = re.search(r"[-(\d][\d\s.+*/()-]*", text)
        try:
            return f"The result is {calculate(found.group().strip()):g}."
        except (ValueError, SyntaxError, ZeroDivisionError):
            return "I cannot calculate that."
    if re.search(r"\b(hi|hello|hey)\b", text):
        return "Hello! " + HELP
    return "I do not know that yet. " + HELP


def process_query(text):
    return {"input": text, "output": answer(text)}


def search(text, sender=None, postback=False):
    return {"text": answer(text)}
