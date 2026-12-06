# equipment-energy-estimate

Estimate electrical energy use (and optional cost) from power, hours, and an optional load factor.

根据功率、时长与可选负载系数，估算用电量（及可选费用）。

## Important / 重要说明

All outputs are **estimates**, not utility bills. There is **no** built-in real-world tariff default. If you pass `--tariff`, that number is whatever you supply (an example rate in docs is an example only).

所有输出均为**估算**，不是电费单。工具**不**内置真实地区电价。若使用 `--tariff`，数值完全由你提供（文档中的示例电价仅为示例）。

## Formula / 公式

```
energy_kWh = power_kW × hours × load_factor
cost       = energy_kWh × tariff_per_kWh   (optional)
```

`load_factor` is a fraction in [0, 1] for average share of the stated power over the period.

`load_factor` 为 [0, 1] 的系数，表示时段内平均占用所给功率的比例。

## Requirements / 依赖

Python 3.9+ (stdlib only).

仅需 Python 3.9+（标准库）。

## Usage / 用法

```bash
python3 equipment_energy_estimate.py --power-kw 5 --hours 8
python3 equipment_energy_estimate.py --power-kw 5 --hours 8 --load-factor 0.6

# Example tariff number only (not a real local default):
python3 equipment_energy_estimate.py --power-kw 2 --hours 10 --tariff 0.15 --currency-label USD
```

## Tests / 测试

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT © 2026 Steven Yu
