# haql-units

Zero-dependency unit conversion library for oil & gas engineering. Part of the [haql](https://github.com/anomalyco/haql) reservoir simulation ecosystem (but works standalone).

## Installation

```bash
pip install haql-units
```

No dependencies outside the Python standard library.

## Usage

### Module-level functions

```python
from haql_units import (
    bbl_to_m3, m3_to_bbl,
    ft_to_m, m_to_ft,
    psi_to_kpa, kpa_to_psi,
    md_to_m2, m2_to_md,
    cp_to_pas, pas_to_cp,
    scf_to_m3, m3_to_scf,
    stb_per_d_to_m3_per_d, m3_per_d_to_stb_per_d,
    f_to_c, c_to_f,
    psi_per_ft_to_kpa_per_m, kpa_per_m_to_psi_per_ft,
    lb_to_kg, kg_to_lb,
    acre_to_m2, m2_to_acre,
)

bbl_to_m3(100)        # 15.8987 m³
ft_to_m(100)          # 30.48 m
psi_to_kpa(5000)      # 34473.8 kPa
f_to_c(212)           # 100.0 °C
```

### Generic `convert()` API

```python
from haql_units import convert

convert(100, "bbl", "m3")          # 15.8987 m³
convert(30.48, "m", "ft")          # 100 ft
convert(32, "°F", "°C")            # 0 °C
convert(0, "°C", "°F")             # 32 °F
convert(100, "cp", "Pa·s")         # 0.1 Pa·s
convert(1, "acre", "m2")           # 4046.86 m²
```

### Conversion provenance — every factor carries its standard

Competitors give you a number. `convert_explained()` gives you the factor
chain *and* the source to defend it with (NIST SP 811, BIPM SI Brochure,
SPE) — so an engineer or regulator can audit a conversion instead of
trusting it.

```python
from haql_units import convert_explained, unit_info, known_units

convert_explained(100, "bbl", "m3")
# {
#   "value": 15.8987294928,
#   "from_unit": "bbl", "to_unit": "m3",
#   "factor": 0.158987294928,
#   "base": "m3",
#   "standard": "1 bbl = 42 US gal = 158.987294928 L (exact)",
#   "citation": "NIST SP 811, Table B.8 (US oil barrel)",
#   "from_standard": "...", "from_citation": "NIST SP 811, Table B.8 ...",
# }

unit_info("psi")        # ("1 psi = 1 lbf/in2 = 6894.757293168361 Pa ...",
                        #  "NIST SP 811, Table B.8; ...")
known_units()           # every unit this module can convert
```

### Dimension-checked `Quantity`

`Quantity` refuses to mix incompatible dimensions (adding bbl + ft raises
`TypeError`), converts transparently when units *are* compatible, and
exposes the same provenance on demand.

```python
from haql_units import Quantity

total = Quantity(1, "bbl") + Quantity(159, "m3")   # OK: same dimension
total.to("m3").value                                # 159.15899 m³
try:
    Quantity(1, "bbl") + Quantity(1, "ft")          # TypeError
except TypeError:
    pass

Quantity(5000, "psi").to_explained("kPa")["from_citation"]  # NIST SP 811 ...
```

## Supported units

| Unit         | Description                      | SI equivalent                |
|--------------|----------------------------------|------------------------------|
| `bbl`        | Barrel (US petroleum)            | 0.158987294928 m³            |
| `m3`         | Cubic metre                      | —                            |
| `ft`         | Foot                             | 0.3048 m (exact)             |
| `m`          | Metre                            | —                            |
| `psi`        | Pound per square inch            | 6.894757293168361 kPa        |
| `kPa`        | Kilopascal                       | —                            |
| `md`         | Millidarcy                       | 9.869233×10⁻¹⁶ m²            |
| `m2`         | Square metre                     | —                            |
| `cp`         | Centipoise                       | 0.001 Pa·s                   |
| `Pa·s`       | Pascal-second                    | —                            |
| `scf`        | Standard cubic foot              | 0.028316846592 m³            |
| `STB/d`      | Stock-tank barrel per day        | 0.158987294928 m³/d          |
| `m3/d`       | Cubic metre per day              | —                            |
| `°F` / `F`   | Degree Fahrenheit                | formula                      |
| `°C` / `C`   | Degree Celsius                   | formula                      |
| `psi/ft`     | Psi per foot                     | 22.620591 kPa/m              |
| `kPa/m`      | Kilopascal per metre             | —                            |
| `lb`         | Pound-mass (avoirdupois)         | 0.45359237 kg (exact)        |
| `kg`         | Kilogram                         | —                            |
| `acre`       | Acre (international, 43 560 ft²) | 4046.8564224 m²              |

## Tests

```bash
python -m unittest tests/test_convert.py   # 43 tests
```

## License

MIT — see [LICENSE](LICENSE).
