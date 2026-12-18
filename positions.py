"""Dependency-free reference selector for defensive prompt routing constraints."""
from collections.abc import Sequence


def select_positions(
    user_indices: Sequence[int], final_prompt_index: int, n: int
) -> tuple[int, ...]:
    """Return sorted unique logical, unpadded indices.

    User indices must be verified by the caller against the formatted prompt.
    n=1 reproduces the final-prompt position; n=4 adds nearest-rank quartiles.
    This reference does not perform tokenization or tensor gathering.
    """
    if n not in (1, 4):
        raise ValueError("Only n=1 and n=4 are defined in this pilot")
    if final_prompt_index < 0:
        raise ValueError("Final prompt index must be nonnegative")
    indices = tuple(user_indices)
    if any(i < 0 or i > final_prompt_index for i in indices):
        raise ValueError("User indices must lie within the formatted prompt")
    if any(a >= b for a, b in zip(indices, indices[1:])):
        raise ValueError("User indices must be strictly increasing")
    if n == 1:
        return (final_prompt_index,)
    if not indices:
        raise ValueError("n=4 requires a verified nonempty user span")
    length = len(indices)
    quartiles = (indices[(k * length + 3) // 4 - 1] for k in (1, 2, 3))
    return tuple(sorted({final_prompt_index, *quartiles}))
