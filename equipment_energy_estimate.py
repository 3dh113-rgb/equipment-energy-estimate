#!/usr/bin/env python3
"""Estimate electrical energy (and optional cost) from power, hours, and load factor."""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional


def estimate_energy_kwh(
    power_kw: float, hours: float, load_factor: float = 1.0
) -> float:
    """
    energy_kWh = power_kW × hours × load_factor

    load_factor is a dimensionless fraction in [0, 1] representing average
    fraction of nameplate/rated power drawn over the period. Output is an estimate.
    """
    if power_kw < 0:
        raise ValueError("power_kw must be non-negative")
    if hours < 0:
        raise ValueError("hours must be non-negative")
    if not (0.0 <= load_factor <= 1.0):
        raise ValueError("load_factor must be between 0 and 1 inclusive")
    return power_kw * hours * load_factor


def estimate_cost(energy_kwh: float, tariff_per_kwh: float) -> float:
    """cost = energy_kWh × tariff. Tariff currency is caller-defined."""
    if tariff_per_kwh < 0:
        raise ValueError("tariff must be non-negative")
    return energy_kwh * tariff_per_kwh


def _fmt(x: float) -> str:
    return f"{x:.6g}"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="equipment-energy-estimate",
        description=(
            "Estimate kWh (and optional cost) from power_kW × hours × load_factor. "
            "All outputs are estimates."
        ),
    )
    p.add_argument(
        "--power-kw",
        type=float,
        required=True,
        dest="power_kw",
        help="Power in kilowatts (e.g. nameplate or measured average)",
    )
    p.add_argument(
        "--hours",
        type=float,
        required=True,
        help="Duration in hours",
    )
    p.add_argument(
        "--load-factor",
        type=float,
        default=1.0,
        dest="load_factor",
        help="Average load as fraction of power (0..1, default 1.0)",
    )
    p.add_argument(
        "--tariff",
        type=float,
        default=None,
        help="Optional currency per kWh (example number only — not a real default tariff)",
    )
    p.add_argument(
        "--currency-label",
        default="currency",
        dest="currency_label",
        help="Label for tariff currency in output (default: currency)",
    )
    return p


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        energy = estimate_energy_kwh(args.power_kw, args.hours, args.load_factor)
        print(f"power_kw: {_fmt(args.power_kw)}")
        print(f"hours: {_fmt(args.hours)}")
        print(f"load_factor: {_fmt(args.load_factor)}")
        print(f"energy_kWh: {_fmt(energy)} (estimate)")
        if args.tariff is not None:
            cost = estimate_cost(energy, args.tariff)
            print(f"tariff_per_kWh: {_fmt(args.tariff)} {args.currency_label} (user-supplied)")
            print(f"cost: {_fmt(cost)} {args.currency_label} (estimate)")
        print("note: all figures are estimates, not utility bills")
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
