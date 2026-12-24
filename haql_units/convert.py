_LINEAR = {
    "bbl":       (0.158987294928, "m3"),
    "m3":        (1.0, "m3"),
    "ft":        (0.3048, "m"),
    "m":         (1.0, "m"),
    "psi":       (6.894757293168361, "kPa"),
    "kPa":       (1.0, "kPa"),
    "kpa":       (1.0, "kPa"),
    "md":        (9.869233e-16, "m2"),
    "m2":        (1.0, "m2"),
    "cp":        (0.001, "Pa·s"),
    "Pa·s":      (1.0, "Pa·s"),
    "Pa.s":      (1.0, "Pa·s"),
    "scf":       (0.028316846592, "m3"),
    "STB/d":     (0.158987294928, "m3/d"),
    "stb/d":     (0.158987294928, "m3/d"),
    "stb_per_d": (0.158987294928, "m3/d"),
    "m3/d":      (1.0, "m3/d"),
    "lb":        (0.45359237, "kg"),
    "kg":        (1.0, "kg"),
    "acre":      (4046.8564224, "m2"),
    "psi/ft":    (6.894757293168361 / 0.3048, "kPa/m"),
    "kPa/m":     (1.0, "kPa/m"),
    "kpa/m":     (1.0, "kPa/m"),
}

# Provenance for every unit: which standard defines the size, and where a
# challenger can look it up. This is the part that makes a conversion
# defensible -- a number is a claim, a citation makes it an argument.
_UNIT_STANDARDS = {
    "bbl":       ("1 bbl = 42 US gal = 158.987294928 L (exact; 1 US gal = 231 in3 exact)",
                  "NIST SP 811, Table B.8 (barrel, petroleum, 42 U.S. gallons; tabulated 1.589 873 E-01 m3)"),
    "m3":        ("SI base unit, 1 m3",
                  "BIPM, SI Brochure 9th ed."),
    "ft":        ("1 ft = 0.3048 m (exact)",
                  "NIST SP 811, Sec. B.6 and Table B.8 (foot, international)"),
    "m":         ("SI base unit, 1 m",
                  "BIPM, SI Brochure 9th ed."),
    "psi":       ("1 psi = 1 lbf/in2 = 6894.757293168361 Pa (derived from exact lb, in, and g_n)",
                  "NIST SP 811, Table B.8 (pound-force per square inch; tabulated 6.894 757 E+03 Pa)"),
    "kPa":       ("SI derived unit, 1000 Pa",
                  "BIPM, SI Brochure 9th ed."),
    "kpa":       ("SI derived unit, 1000 Pa (lower-case alias)",
                  "BIPM, SI Brochure 9th ed."),
    "md":        ("1 md = 1/1000 darcy; 1 darcy = 9.869233e-13 m2 (tabulated)",
                  "NIST SP 811, Table B.8 (darcy, footnote 14); millidarcy is 10^-3 darcy"),
    "m2":        ("SI derived unit, 1 m2",
                  "BIPM, SI Brochure 9th ed."),
    "cp":        ("1 cP = 1 mPa·s = 0.001 Pa·s (exact); 1 poise = 0.1 Pa·s",
                  "NIST SP 811, Sec. 8.8 and Table B.8 (centipoise)"),
    "Pa·s":      ("SI derived unit, 1 Pa·s",
                  "BIPM, SI Brochure 9th ed."),
    "Pa.s":      ("SI derived unit, 1 Pa·s (dot alias)",
                  "BIPM, SI Brochure 9th ed."),
    "scf":       ("1 scf = 1 ft3 = 0.028316846592 m3 (exact; standard T/P must be stated separately)",
                  "NIST SP 811, Table B.8 (cubic foot, 2.831 685 E-02 m3)"),
    "STB/d":     ("1 STB = 1 bbl at stock-tank conditions",
                  "SPE; NIST SP 811, Table B.8"),
    "stb/d":     ("1 STB = 1 bbl at stock-tank conditions",
                  "SPE; NIST SP 811, Table B.8"),
    "stb_per_d": ("1 STB = 1 bbl at stock-tank conditions",
                  "SPE; NIST SP 811, Table B.8"),
    "m3/d":      ("SI derived unit per day, 1 m3/d",
                  "BIPM; ISO 80000-1"),
    "lb":        ("1 lb = 0.45359237 kg (exact)",
                  "NIST SP 811, Table B.8 (avoirdupois pound)"),
    "kg":        ("SI base unit, 1 kg",
                  "BIPM, SI Brochure 9th ed."),
    "acre":      ("1 acre = 43 560 ft2 = 4046.8564224 m2 (exact, international foot)",
                  "NIST SP 811, Sec. B.6 and Table B.8; note Table B.8 lists the U.S. survey-foot acre as 4.046 873 E+03 m2 (footnote 7), which differs from this international acre"),
    "psi/ft":    ("gradient: psi per ft (derived from psi and ft)",
                  "NIST SP 811; derived in this module"),
    "kPa/m":     ("gradient: kPa per m (derived)",
                  "BIPM; derived in this module"),
    "kpa/m":     ("gradient: kPa per m (derived, lower-case alias)",
                  "BIPM; derived in this module"),
}

_TEMPERATURE_UNITS = {"°F", "F", "°C", "C"}

_TEMPERATURE_STANDARDS = {
    "°F": ("t_C = (t_F - 32) x 5/9",
           "NIST SP 811, Table B.8 (degree Fahrenheit, temperature)"),
    "F":  ("t_C = (t_F - 32) x 5/9",
           "NIST SP 811, Table B.8 (degree Fahrenheit, temperature)"),
    "°C": ("t_C = T_K - 273.15 (degree Celsius)",
           "BIPM, SI Brochure 9th ed.; NIST SP 811, Sec. 8.5 and Table B.8"),
    "C":  ("t_C = T_K - 273.15 (degree Celsius)",
           "BIPM, SI Brochure 9th ed.; NIST SP 811, Sec. 8.5 and Table B.8"),
}


def unit_info(unit):
    """Standard and source for a unit, as ``(standard, citation)`` or None."""
    unit = str(unit).strip()
    info = _UNIT_STANDARDS.get(unit)
    if info is not None:
        return info
    return _TEMPERATURE_STANDARDS.get(unit)


def known_units():
    """Every unit this module can convert, lower-cased except SI exact forms."""
    return sorted(
        set(_LINEAR.keys()) | _TEMPERATURE_UNITS, key=lambda u: u.lower()
    )


def bbl_to_m3(bbl):
    return bbl * 0.158987294928


def m3_to_bbl(m3):
    return m3 / 0.158987294928


def ft_to_m(ft):
    return ft * 0.3048


def m_to_ft(m):
    return m / 0.3048


def psi_to_kpa(psi):
    return psi * 6.894757293168361


def kpa_to_psi(kpa):
    return kpa / 6.894757293168361


def md_to_m2(md):
    return md * 9.869233e-16


def m2_to_md(m2):
    return m2 / 9.869233e-16


def cp_to_pas(cp):
    return cp * 0.001


def pas_to_cp(pas):
    return pas / 0.001


def scf_to_m3(scf):
    return scf * 0.028316846592


def m3_to_scf(m3):
    return m3 / 0.028316846592


def stb_per_d_to_m3_per_d(stbpd):
    return stbpd * 0.158987294928


def m3_per_d_to_stb_per_d(m3pd):
    return m3pd / 0.158987294928


def f_to_c(f):
    return (f - 32.0) * 5.0 / 9.0


def c_to_f(c):
    return c * 9.0 / 5.0 + 32.0


def psi_per_ft_to_kpa_per_m(psi_ft):
    return psi_ft * 6.894757293168361 / 0.3048


def kpa_per_m_to_psi_per_ft(kpa_m):
    return kpa_m / 6.894757293168361 * 0.3048


def lb_to_kg(lb):
    return lb * 0.45359237


def kg_to_lb(kg):
    return kg / 0.45359237


def acre_to_m2(acre):
    return acre * 4046.8564224


def m2_to_acre(m2):
    return m2 / 4046.8564224


def convert(value, from_unit, to_unit):
    from_unit = from_unit.strip()
    to_unit = to_unit.strip()

    if {from_unit, to_unit}.issubset(_TEMPERATURE_UNITS):
        if from_unit in ("°F", "F") and to_unit in ("°C", "C"):
            return f_to_c(value)
        elif from_unit in ("°C", "C") and to_unit in ("°F", "F"):
            return c_to_f(value)
        else:
            return value

    if from_unit not in _LINEAR:
        raise ValueError(f"Unknown unit: {from_unit!r}")
    if to_unit not in _LINEAR:
        raise ValueError(f"Unknown unit: {to_unit!r}")

    factor_a, base_a = _LINEAR[from_unit]
    factor_b, base_b = _LINEAR[to_unit]
    if base_a != base_b:
        raise ValueError(
            f"Cannot convert {from_unit!r} (base {base_a!r}) "
            f"to {to_unit!r} (base {base_b!r})"
        )
    return value * factor_a / factor_b


def _require_number(value):
    if not isinstance(value, (int, float)):
        raise TypeError(
            f"quantity must be int or float, got {type(value).__name__}"
        )


def convert_explained(value, from_unit, to_unit):
    """Convert and return the factor chain so the answer is defensible.

    Returns a dict::

        {
          "value": <converted>,
          "from_unit": ..., "to_unit": ...,
          "factor": <multiplier used>,
          "base": <shared dimension>,
          "standard": "1 bbl = 42 US gal = 158.987294928 L (exact)",
          "citation": "NIST SP 811, Table B.8 (US oil barrel)",
        }
    """
    _require_number(value)
    from_unit = from_unit.strip()
    to_unit = to_unit.strip()

    if from_unit == to_unit:
        std = unit_info(from_unit)
        return {
            "value": value,
            "from_unit": from_unit,
            "to_unit": to_unit,
            "factor": 1.0,
            "base": from_unit,
            "standard": std[0] if std else "identity conversion",
            "citation": std[1] if std else "no conversion needed",
            "from_standard": std[0] if std else None,
            "from_citation": std[1] if std else None,
        }

    if {from_unit, to_unit}.issubset(_TEMPERATURE_UNITS):
        result = convert(value, from_unit, to_unit)
        std_f = unit_info(from_unit)
        std_t = unit_info(to_unit)
        return {
            "value": result,
            "from_unit": from_unit,
            "to_unit": to_unit,
            "factor": None,
            "base": "temperature",
            "standard": std_t[0],
            "citation": std_t[1],
            "from_standard": std_f[0],
            "from_citation": std_f[1],
        }

    if from_unit not in _LINEAR:
        raise ValueError(f"Unknown unit: {from_unit!r}")
    if to_unit not in _LINEAR:
        raise ValueError(f"Unknown unit: {to_unit!r}")

    factor_a, base_a = _LINEAR[from_unit]
    factor_b, base_b = _LINEAR[to_unit]
    if base_a != base_b:
        raise ValueError(
            f"Cannot convert {from_unit!r} (base {base_a!r}) "
            f"to {to_unit!r} (base {base_b!r})"
        )
    std = unit_info(to_unit)
    from_std = unit_info(from_unit)
    return {
        "value": value * factor_a / factor_b,
        "from_unit": from_unit,
        "to_unit": to_unit,
        "factor": factor_a / factor_b,
        "base": base_a,
        "standard": std[0],
        "citation": std[1],
        "from_standard": from_std[0],
        "from_citation": from_std[1],
    }


class Quantity:
    """A dimension-checked numeric quantity with explicit unit provenance.

    Values carry their unit, so a + b refuses to mix bbl and m3, and
    ``to_explained`` produces the conversion factor plus its standard
    citation for every arithmetic step.
    """

    __slots__ = ("unit", "value")

    def __init__(self, value, unit):
        _require_number(value)
        unit = str(unit).strip()
        if unit not in _LINEAR and unit not in _TEMPERATURE_UNITS:
            raise ValueError(f"Unknown unit: {unit!r}")
        self.value = float(value)
        self.unit = unit

    def __repr__(self):
        return f"Quantity({self.value!r}, {self.unit!r})"

    def __eq__(self, other):
        if not isinstance(other, Quantity):
            return NotImplemented
        return self.value == other.value and self.unit == other.unit

    def _same_dimension(self, other, op):
        if other.unit == self.unit:
            return True
        if self.unit in _TEMPERATURE_UNITS and other.unit in _TEMPERATURE_UNITS:
            return True
        self_base = _LINEAR.get(self.unit, (None, None))[1]
        other_base = _LINEAR.get(other.unit, (None, None))[1]
        if self_base is None or other_base is None or self_base != other_base:
            raise TypeError(
                f"{op}: {self.unit!r} and {other.unit!r} "
                f"have different dimensions"
            )
        return True

    def __add__(self, other):
        if not isinstance(other, Quantity):
            return NotImplemented
        self._same_dimension(other, "+")
        other_in_self = other.to(self.unit) if other.unit != self.unit else other
        return Quantity(self.value + other_in_self.value, self.unit)

    __radd__ = __add__

    def __sub__(self, other):
        if not isinstance(other, Quantity):
            return NotImplemented
        self._same_dimension(other, "-")
        other_in_self = other.to(self.unit) if other.unit != self.unit else other
        return Quantity(self.value - other_in_self.value, self.unit)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Quantity(self.value * float(other), self.unit)
        return NotImplemented

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return Quantity(self.value / float(other), self.unit)
        return NotImplemented

    def to(self, unit):
        """Convert to ``unit``, returning a new Quantity."""
        return Quantity(convert(self.value, self.unit, unit), unit)

    def to_explained(self, unit):
        """Convert to ``unit`` and return the provenance dict."""
        return convert_explained(self.value, self.unit, unit)
