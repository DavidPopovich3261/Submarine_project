import random




def init_game(size: int, n_ships: int, max_shots: int, *, rng: random.Random | None = None) -> dict:
    state={
        "size": int,
        "ships": list[list[int]],
        "shots": list[list[bool]],
        "n_ships": int,
        "max_shots": int,
        "shots_used": int
    }
    return state


def shoot(state: dict, x: int, y: int) -> tuple[bool, str]:
    pass


def is_won(state: dict) -> bool:
    pass


def is_lost(state: dict) -> bool:
    pass


def shots_left(state: dict) -> int:
    pass


def remaining_ships(state: dict) -> int:
    pass


