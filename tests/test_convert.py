import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from haql_units.convert import (
    Quantity,
    acre_to_m2,
    bbl_to_m3,
    c_to_f,
    convert,
    convert_explained,
    cp_to_pas,
    f_to_c,
    ft_to_m,
    kg_to_lb,
    known_units,
    kpa_per_m_to_psi_per_ft,
    kpa_to_psi,
    lb_to_kg,
    m2_to_acre,
    m2_to_md,
    m3_per_d_to_stb_per_d,
    m3_to_bbl,
    m3_to_scf,
    m_to_ft,
    md_to_m2,
    pas_to_cp,
    psi_per_ft_to_kpa_per_m,
    psi_to_kpa,
    scf_to_m3,
    stb_per_d_to_m3_per_d,
    unit_info,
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


class TestProvenance(unittest.TestCase):
    def test_unit_info_has_standard_and_citation(self):
        standard, citation = unit_info("bbl")
        self.assertIn("158.987294928", standard)
        self.assertIn("NIST", citation)
        self.assertIsNone(unit_info("parsec"))

    def test_known_units_covers_everything(self):
        for u in ["bbl", "m3", "ft", "psi", "md", "cp", "scf",
                  "STB/d", "lb", "acre", "°F", "°C"]:
            self.assertIn(u, known_units())

    def test_convert_explained_factor(self):
        exp = convert_explained(100, "bbl", "m3")
        self.assertAlmostEqual(exp["value"], 15.8987294928, places=10)
        self.assertEqual(exp["base"], "m3")
        self.assertAlmostEqual(exp["factor"], 0.158987294928, places=15)
        self.assertIn("BIPM", exp["citation"])
        self.assertIn("NIST", exp["from_citation"])

    def test_convert_explained_matches_convert(self):
        for fr, to in [("psi", "kPa"), ("md", "m2"), ("ft", "m"),
                       ("acre", "m2"), ("cp", "Pa·s"), ("scf", "m3")]:
            exp = convert_explained(7.5, fr, to)
            self.assertAlmostEqual(exp["value"], convert(7.5, fr, to),
                                   places=10)

    def test_convert_explained_temperature_has_two_citations(self):
        exp = convert_explained(32, "F", "C")
        self.assertAlmostEqual(exp["value"], 0.0, places=6)
        self.assertIsNone(exp["factor"])
        self.assertIn("reference", exp["from_standard"])
        self.assertIn("BIPM", exp["citation"])

    def test_convert_explained_rejects_non_number(self):
        with self.assertRaises(TypeError):
            convert_explained("lots", "bbl", "m3")

    def test_convert_explained_incompatible(self):
        with self.assertRaises(ValueError):
            convert_explained(1, "bbl", "ft")


class TestQuantity(unittest.TestCase):
    def test_construct_and_convert(self):
        q = Quantity(100, "bbl")
        c = q.to("m3")
        self.assertEqual(c.unit, "m3")
        self.assertAlmostEqual(c.value, 15.8987294928, places=10)

    def test_same_unit_arithmetic(self):
        self.assertEqual(Quantity(10, "m3") + Quantity(5, "m3"),
                         Quantity(15, "m3"))
        self.assertEqual(Quantity(10, "m3") - Quantity(5, "m3"),
                         Quantity(5, "m3"))
        self.assertEqual(Quantity(2, "bbl") * 3, Quantity(6, "bbl"))
        self.assertEqual(Quantity(6, "bbl") / 2, Quantity(3, "bbl"))

    def test_cross_unit_arithmetic_is_dimension_checked(self):
        total = Quantity(1, "bbl") + Quantity(159, "m3")
        self.assertAlmostEqual(total.to("m3").value, 159.158987294928, places=9)
        diff = Quantity(100, "m3") - Quantity(1, "bbl")
        self.assertAlmostEqual(diff.to("m3").value, 99.841012705072, places=9)

    def test_dimension_mismatch_rejected(self):
        with self.assertRaises(TypeError):
            _ = Quantity(1, "bbl") + Quantity(1, "ft")
        with self.assertRaises(TypeError):
            _ = Quantity(1, "psi") - Quantity(1, "m")

    def test_unknown_unit_rejected(self):
        with self.assertRaises(ValueError):
            Quantity(1, "walrus")

    def test_non_numeric_rejected(self):
        with self.assertRaises(TypeError):
            Quantity("one", "bbl")

    def test_to_explained(self):
        exp = Quantity(5000, "psi").to_explained("kPa")
        self.assertAlmostEqual(exp["value"], 34473.786465841804, places=6)
        self.assertIn("NIST", exp["from_citation"])
        self.assertIn("6894.757293168361", exp["from_standard"])

    def test_quantity_number_operations(self):
        self.assertEqual(Quantity(3, "ft") * 2, Quantity(6, "ft"))
        self.assertEqual(2 * Quantity(3, "ft"), Quantity(6, "ft"))
        self.assertEqual(Quantity(6, "ft") / 3, Quantity(2, "ft"))


if __name__ == "__main__":
    unittest.main()
