#!/usr/bin/env python3
"""Tests for equipment_energy_estimate."""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from equipment_energy_estimate import estimate_cost, estimate_energy_kwh, main


class TestEnergy(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(estimate_energy_kwh(2.0, 3.0), 6.0)
        self.assertAlmostEqual(estimate_energy_kwh(2.0, 3.0, 0.5), 3.0)

    def test_bad_load(self):
        with self.assertRaises(ValueError):
            estimate_energy_kwh(1.0, 1.0, 1.5)
        with self.assertRaises(ValueError):
            estimate_energy_kwh(-1.0, 1.0)


class TestCost(unittest.TestCase):
    def test_cost(self):
        # Example tariff number only
        self.assertAlmostEqual(estimate_cost(10.0, 0.12), 1.2)


class TestCLI(unittest.TestCase):
    def test_cli(self):
        self.assertEqual(
            main(["--power-kw", "5", "--hours", "2", "--load-factor", "0.8"]),
            0,
        )

    def test_cli_tariff(self):
        self.assertEqual(
            main(
                [
                    "--power-kw",
                    "1",
                    "--hours",
                    "10",
                    "--tariff",
                    "0.15",
                    "--currency-label",
                    "USD",
                ]
            ),
            0,
        )


if __name__ == "__main__":
    unittest.main()
