# Off-Grid Solar Load Calculator Pro

[![GitHub Release](https://img.shields.io/github/v/release/hellohukam/Off-Grid-Solar-Load-Calculator?color=f39c12&logo=github)](https://github.com/hellohukam/Off-Grid-Solar-Load-Calculator/releases)
[![Platform](https://img.shields.io/badge/platform-Windows%20x64-blue.svg)](https://github.com/hellohukam/Off-Grid-Solar-Load-Calculator/releases)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A precision standalone Windows desktop engineering utility designed to calculate total daily energy consumption, required photovoltaic (PV) solar array wattage, and battery storage bank capacity for off-grid power systems.

---

## Key Features

- **Dynamic Appliance Load Modeling**: Add, edit, and manage multiple AC/DC appliances with customizable power ratings (Watts), quantity, and daily operating hours.
- **Comprehensive Loss Factoring**: Automatically calculates real-world electrical system inefficiencies, including inverter conversion efficiency (85%) and general wiring/battery losses (20%).
- **Battery Bank Sizing & Lifespan Protection**: Recommends battery bank capacity in Amp-Hours (Ah) based on standard 50% Depth of Discharge (DoD) for lead-acid/AGM or configurable reserve margins.
- **Multi-Voltage System Architecture**: Switch seamlessly between 12V, 24V, and 48V DC system bus voltages.
- **100% Offline & Local Math Engine**: No internet connection, cloud APIs, or telemetry required.
- **Sleek Modern Desktop GUI**: Built using Tkinter with an intuitive tabular interface and immediate calculation results.

---

## Quick Start (Pre-built Binary)

1. Download `SolarLoadCalculator.exe` from the [Releases](https://github.com/hellohukam/Off-Grid-Solar-Load-Calculator/releases) page.
2. Run `SolarLoadCalculator.exe`.
3. Add your appliances and specify their wattage, quantity, and daily runtime.
4. Input your region's average peak **Sun Hours** (e.g., 4.5 to 5.5 hours) and select system **Voltage** (12V / 24V / 48V).
5. Click **CALCULATE SYSTEM** to inspect the required Solar Array (Watts) and Battery Bank (Ah).

---

## Running from Source

### Prerequisites
- Python 3.10+

### Installation

```bash
# Clone the repository
git clone https://github.com/hellohukam/Off-Grid-Solar-Load-Calculator.git
cd Off-Grid-Solar-Load-Calculator

# Install build dependencies
pip install pyinstaller
```

### Run Application
```bash
python src/main.py
```

---

## Building Standalone Executable

To compile into a standalone `.exe` using PyInstaller:

```bash
pyinstaller SolarLoadCalculator.spec
```

The compiled binary will be placed in the `dist/` directory.

---

## Technical Stack

- **GUI Framework**: Tkinter / TTK
- **Math & Logic**: Pure Python standard library
- **Binary Compiler**: PyInstaller

---

## License & Author

Developed and maintained by [hellohukam](https://github.com/hellohukam). Released under the MIT License.
