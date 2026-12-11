#!/usr/bin/env python3
"""
6d120 Turn Order Resolver for 6 Players (720 Permutations)
Supports both the 6-die factoradic modulo method and the 1d6 + 1d120 block lookup.
"""

import argparse
import itertools
import random
import sys

DEFAULT_PLAYERS = ["A", "B", "C", "D", "E", "F"]


def resolve_6d120(rolls: list[int], players: list[str]) -> list[str]:
    if len(rolls) != 6 or len(players) != 6:
        raise ValueError("Requires exactly 6 dice rolls and 6 players.")
    for r in rolls:
        if not (1 <= r <= 120):
            raise ValueError(f"Die value {r} out of range (must be 1..120).")

    pool = list(players)
    order = []
    for die in rolls:
        rem = die % len(pool)
        idx = (rem - 1) if rem != 0 else (len(pool) - 1)
        order.append(pool.pop(idx))
    return order


def resolve_id(perm_id: int, players: list[str]) -> list[str]:
    if not (1 <= perm_id <= 720):
        raise ValueError("Permutation ID must be between 1 and 720.")
    perms = list(itertools.permutations(players))
    return list(perms[perm_id - 1])


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Resolve 6-player turn order from 6d120 rolls or a 1..720 permutation ID."
    )
    parser.add_argument(
        "rolls",
        nargs="*",
        type=int,
        help="Six d120 roll values (1-120). Omit to simulate a virtual 6d120 roll.",
    )
    parser.add_argument(
        "-p",
        "--players",
        nargs=6,
        default=DEFAULT_PLAYERS,
        metavar=("P1", "P2", "P3", "P4", "P5", "P6"),
        help="Custom names for the 6 players (default: A B C D E F).",
    )
    parser.add_argument(
        "--id",
        type=int,
        help="Look up a specific permutation ID (1-720) directly.",
    )
    parser.add_argument(
        "--block",
        nargs=2,
        type=int,
        metavar=("D6", "D120"),
        help="Resolve using 1d6 (1-6) and 1d120 (1-120) block indexing.",
    )

    args = parser.parse_args()

    try:
        if args.id is not None:
            order = resolve_id(args.id, args.players)
            print(f"ID #{args.id:03d}: " + " -> ".join(order))
            return

        if args.block is not None:
            d6, d120 = args.block
            if not (1 <= d6 <= 6 and 1 <= d120 <= 120):
                raise ValueError("Block values must be D6 (1-6) and D120 (1-120).")
            perm_id = (d6 - 1) * 120 + d120
            order = resolve_id(perm_id, args.players)
            print(f"Block {d6}, d120={d120} (ID #{perm_id:03d}): " + " -> ".join(order))
            return

        if len(args.rolls) == 0:
            rolls = [random.randint(1, 120) for _ in range(6)]
            source = "Simulated 6d120"
        elif len(args.rolls) == 6:
            rolls = args.rolls
            source = "Input 6d120"
        else:
            parser.error("Provide either 6 roll values or none to simulate.")

        order = resolve_6d120(rolls, args.players)
        print(f"{source}: {rolls}")
        print("Turn Order: " + " -> ".join(order))

    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
