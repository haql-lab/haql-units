import sys
import os
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from haql_units.convert import (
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
    convert,
)


def round_trip(func_fwd, func_rev, value):
    return func_fwd(func_rev(value))


class TestLinearConversions(unittest.TestCase):
    def test_bbl_m3_round_trip(self):
        for v in [0, 1, 100, 0.5, 1000]:
            self.assertAlmostEqual(v, m3_to_bbl(bbl_to_m3(v)), places=10)

    def test_bbl_m3_known(self):
        result = bbl_to_m3(100)
        self.assertAlmostEqual(result, 15.8987294928, places=4)

    def test_ft_m_round_trip(self):
        for v in [0, 1, 100, 0.3048, 500]:
            self.assertAlmostEqual(v, m_to_ft(ft_to_m(v)), places=10)

    def test_ft_m_known(self):
        result = ft_to_m(100)
        self.assertAlmostEqual(result, 30.48, places=4)

    def test_psi_kpa_round_trip(self):
        for v in [0, 14.7, 100, 5000]:
            self.assertAlmostEqual(v, kpa_to_psi(psi_to_kpa(v)), places=10)

    def test_psi_kpa_known(self):
        result = psi_to_kpa(100)
        self.assertAlmostEqual(result, 689.4757293168361, places=4)

    def test_md_m2_round_trip(self):
        for v in [0, 1, 100, 1000]:
            self.assertAlmostEqual(v, m2_to_md(md_to_m2(v)), places=10)

    def test_md_m2_known(self):
        result = md_to_m2(100)
        self.assertAlmostEqual(result, 9.869233e-14, places=20)

    def test_cp_pas_round_trip(self):
        for v in [0, 1, 0.5, 100]:
            self.assertAlmostEqual(v, pas_to_cp(cp_to_pas(v)), places=10)

    def test_cp_pas_known(self):
        result = cp_to_pas(100)
        self.assertAlmostEqual(result, 0.1, places=4)

    def test_scf_m3_round_trip(self):
        for v in [0, 1, 100, 1000]:
            self.assertAlmostEqual(v, m3_to_scf(scf_to_m3(v)), places=10)

    def test_scf_m3_known(self):
        result = scf_to_m3(100)
        self.assertAlmostEqual(result, 2.8316846592, places=4)

    def test_stb_per_d_m3_per_d_round_trip(self):
        for v in [0, 1, 1000]:
            self.assertAlmostEqual(v, m3_per_d_to_stb_per_d(stb_per_d_to_m3_per_d(v)), places=10)

    def test_lb_kg_round_trip(self):
        for v in [0, 1, 100, 200]:
            self.assertAlmostEqual(v, kg_to_lb(lb_to_kg(v)), places=10)

    def test_lb_kg_known(self):
        result = lb_to_kg(100)
        self.assertAlmostEqual(result, 45.359237, places=4)

    def test_acre_m2_round_trip(self):
        for v in [0, 1, 100]:
            self.assertAlmostEqual(v, m2_to_acre(acre_to_m2(v)), places=10)

    def test_acre_m2_known(self):
        result = acre_to_m2(1)
        self.assertAlmostEqual(result, 4046.8564224, places=4)

    def test_psi_per_ft_kpa_per_m_round_trip(self):
        for v in [0, 0.5, 1, 10]:
            self.assertAlmostEqual(v, kpa_per_m_to_psi_per_ft(psi_per_ft_to_kpa_per_m(v)), places=10)

    def test_negative_values(self):
        self.assertAlmostEqual(bbl_to_m3(-10), -1.58987294928, places=10)
        self.assertAlmostEqual(ft_to_m(-10), -3.048, places=10)
        self.assertAlmostEqual(psi_to_kpa(-10), -68.94757293168361, places=10)

    def test_zero(self):
        self.assertEqual(bbl_to_m3(0), 0.0)
        self.assertEqual(ft_to_m(0), 0.0)
        self.assertEqual(psi_to_kpa(0), 0.0)
        self.assertEqual(md_to_m2(0), 0.0)
        self.assertEqual(cp_to_pas(0), 0.0)
        self.assertEqual(scf_to_m3(0), 0.0)
        self.assertEqual(lb_to_kg(0), 0.0)
        self.assertEqual(acre_to_m2(0), 0.0)


class TestTemperatureConversions(unittest.TestCase):
    def test_f_c_round_trip(self):
        for v in [-40, 0, 32, 100, 212, -200, 1000]:
            self.assertAlmostEqual(v, c_to_f(f_to_c(v)), places=10)

    def test_f_c_known(self):
        self.assertAlmostEqual(f_to_c(32), 0.0, places=6)
        self.assertAlmostEqual(f_to_c(212), 100.0, places=6)
        self.assertAlmostEqual(f_to_c(-40), -40.0, places=6)

    def test_c_f_known(self):
        self.assertAlmostEqual(c_to_f(0), 32.0, places=6)
        self.assertAlmostEqual(c_to_f(100), 212.0, places=6)
        self.assertAlmostEqual(c_to_f(-40), -40.0, places=6)


class TestGenericConvert(unittest.TestCase):
    def test_linear_units(self):
        cases = [
            (100, "bbl", "m3", bbl_to_m3(100)),
            (30.48, "m", "ft", m_to_ft(30.48)),
            (5000, "psi", "kPa", psi_to_kpa(5000)),
            (100, "cp", "Pa·s", cp_to_pas(100)),
            (100, "cp", "Pa.s", cp_to_pas(100)),
            (1, "acre", "m2", acre_to_m2(1)),
        ]
        for value, from_u, to_u, expected in cases:
            self.assertAlmostEqual(convert(value, from_u, to_u), expected, places=10)

    def test_temperature(self):
        self.assertAlmostEqual(convert(32, "°F", "°C"), 0.0, places=6)
        self.assertAlmostEqual(convert(0, "°C", "°F"), 32.0, places=6)
        self.assertAlmostEqual(convert(-40, "F", "C"), -40.0, places=6)
        self.assertAlmostEqual(convert(100, "C", "F"), 212.0, places=6)

    def test_identity_conversion(self):
        for unit in ["bbl", "m3", "ft", "m", "psi", "kPa", "md", "m2", "cp", "scf", "lb", "kg", "acre"]:
            self.assertAlmostEqual(convert(42, unit, unit), 42.0, places=10)

    def test_incompatible_units(self):
        with self.assertRaises(ValueError):
            convert(1, "bbl", "ft")

    def test_unknown_unit(self):
        with self.assertRaises(ValueError):
            convert(1, "unknown", "m3")
        with self.assertRaises(ValueError):
            convert(1, "m3", "unknown")


if __name__ == "__main__":
    unittest.main()
