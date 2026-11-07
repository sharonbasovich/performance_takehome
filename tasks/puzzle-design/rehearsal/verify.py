"""Example stdin verifier for the public packaging rehearsal."""

import json
import sys

ANSWER_LIMIT = 32 * 1024


def check_answer(raw: bytes) -> tuple[bool, str]:
    if len(raw) > ANSWER_LIMIT:
        return False, "answer exceeds 32 KiB"
    try:
        answer = json.loads(raw.decode("utf-8"))
    except (ValueError, RecursionError):
        return False, "expected a UTF-8 JSON array"
    if not isinstance(answer, list) or len(answer) != 2:
        return False, "expected two values"
    if any(type(value) is not int or not 1 <= value <= 6 for value in answer):
        return False, "values must be integers from 1 to 6"
    if answer[0] == answer[1] or sum(answer) != 7:
        return False, "values must be distinct and sum to 7"
    return True, "answer satisfies the constraints"


if __name__ == "__main__":
    valid, reason = check_answer(sys.stdin.buffer.read(ANSWER_LIMIT + 1))
    print(json.dumps({"valid": valid, "reason": reason}))
