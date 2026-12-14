"""Format byte counts and parse them back."""
from __future__ import annotations

_UNITS = ("B", "KB", "MB", "GB", "TB")


def format_bytes(size: int) -> str:
    if size < 0:
        raise ValueError("byte count must be non-negative")
    value = float(size)
    index = 0
    while value >= 1024 and index < len(_UNITS) - 1:
        value /= 1024
        index += 1
    if index == 0:
        return f"{int(value)} B"
    text = f"{value:.1f}".rstrip("0").rstrip(".")
    return f"{text} {_UNITS[index]}"


def parse_bytes(text: str) -> int:
    raw = (text or "").strip().replace(" ", "")
    if not raw:
        raise ValueError("input must not be empty")
    unit = "B"
    number = raw
    for name in sorted(_UNITS, key=len, reverse=True):
        if raw.upper().endswith(name):
            unit = name
            number = raw[: -len(name)]
            break
    try:
        amount = float(number)
    except ValueError as exc:
        raise ValueError(f"cannot parse value: {text}") from exc
    if amount < 0:
        raise ValueError("byte count must be non-negative")
    power = _UNITS.index(unit)
    return int(amount * (1024**power))


def lesser(left: str, right: str) -> str:
    return left if parse_bytes(left) <= parse_bytes(right) else right


def equal_bytes(left: str, right: str) -> bool:
    return parse_bytes(left) == parse_bytes(right)


def gap_bytes(left: str, right: str) -> int:
    return abs(parse_bytes(left) - parse_bytes(right))


def zero_bytes(text: str) -> bool:
    return parse_bytes(text) == 0


def greater_than(left: str, right: str) -> bool:
    return parse_bytes(left) > parse_bytes(right)


def at_least(left: str, right: str) -> bool:
    return parse_bytes(left) >= parse_bytes(right)


def at_least_kb(text: str) -> bool:
    return parse_bytes(text) >= 1024


def over_mb(text: str) -> bool:
    return parse_bytes(text) > 1024 * 1024


def under_kb(text: str) -> bool:
    return parse_bytes(text) < 1024


def sum_bytes(*texts: str) -> int:
    if not texts:
        raise ValueError("values must not be empty")
    return sum(parse_bytes(text) for text in texts)


def is_bytes(text: str) -> bool:
    try:
        parse_bytes(text)
    except ValueError:
        return False
    return True

def under_mb(text: str) -> bool:
    return parse_bytes(text) < 1024 * 1024

def exact_kb(text: str) -> bool:
    return parse_bytes(text) == 1024

def over_kb(text: str) -> bool:
    return parse_bytes(text) > 1024
