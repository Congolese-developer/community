import contextlib
import io
import json
import unittest

from rdc_provinces import all_provinces, by_former_province, find
from rdc_provinces.__main__ import main


class ProvinceTests(unittest.TestCase):
    def test_26_unique_provinces(self):
        self.assertEqual(len(all_provinces()), 26)
        self.assertEqual(len({p.code for p in all_provinces()}), 26)
        self.assertEqual(len({p.name for p in all_provinces()}), 26)

    def test_find(self):
        for query in ("CD-LU", "lu", "Lualaba", "KOLWEZI"):
            self.assertEqual(find(query).name, "Lualaba", query)
        self.assertEqual(find("equateur").code, "CD-EQ")
        self.assertEqual(find("mbuji mayi").code, "CD-KE")
        self.assertIsNone(find("Atlantide"))
        self.assertIsNone(find("  "))

    def test_former_province(self):
        self.assertEqual(
            {p.name for p in by_former_province("katanga")},
            {"Haut-Katanga", "Haut-Lomami", "Lualaba", "Tanganyika"},
        )

    def test_kinshasa_has_no_capital(self):
        self.assertIsNone(find("Kinshasa").capital)

    def test_cli(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(main(["Goma", "--json"]), 0)
        self.assertEqual(json.loads(out.getvalue())[0]["code"], "CD-NK")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(["Atlantide"]), 1)


if __name__ == "__main__":
    unittest.main()
