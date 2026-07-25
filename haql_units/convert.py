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

_TEMPERATURE_UNITS = {"°F", "F", "°C", "C"}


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
