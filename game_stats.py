from constants import SCORE_MAP


def update_score(current_score: int, kind: int) -> int:
    return current_score + SCORE_MAP[kind]
