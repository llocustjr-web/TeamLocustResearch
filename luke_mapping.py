"""Luke's letter-by-letter command mapping.

Standard layer: each character maps to its ASCII / Unicode code point.
Luke layer: identical, except L and l collapse to the anchor value 0
(command names are normally lowercase, e.g. `kill`; the anchor is applied
case-insensitively here). As a coordinate, -L also evaluates to 0.

Note: Luke encoding is lossy at L/l positions -- 0 there means "anchor",
while standard 0 is NUL -- so keep character positions if you need to
decode back.
"""

ANCHOR_CHARS = {"L", "l"}
ANCHOR_VALUE = 0


def luke_value(ch: str) -> int:
    if len(ch) != 1:
        raise ValueError("expected a single character")
    return ANCHOR_VALUE if ch in ANCHOR_CHARS else ord(ch)


def encode(text: str, mode: str = "luke") -> list[int]:
    if mode == "luke":
        return [luke_value(c) for c in text]
    if mode == "standard":
        return [ord(c) for c in text]
    raise ValueError("mode must be 'luke' or 'standard'")


def encode_binary(text: str, mode: str = "luke", width: int = 8) -> list[str]:
    return [f"{v:0{width}b}" for v in encode(text, mode)]


def decode_standard(values: list[int]) -> str:
    return "".join(chr(v) for v in values)


if __name__ == "__main__":
    for word in ["KILL", "kill", "LUKE", "LOCUST"]:
        print(word, "standard:", encode(word, "standard"), " luke:", encode(word))
