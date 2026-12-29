import unittest
from urllib.parse import urlsplit

import catalog


class CatalogTests(unittest.TestCase):
    def test_repositories_and_commits(self):
        rows = catalog.load()
        self.assertTrue(rows)
        self.assertEqual(len(rows), len({row["url"] for row in rows}))
        for row in rows:
            self.assertTrue(all(value.strip() for value in row.values()))
            uri = urlsplit(row["url"])
            self.assertEqual((uri.scheme, uri.netloc), ("https", "github.com"))
            self.assertRegex(uri.path, r"^/pedronipalhares/[a-z0-9-]+-extractor$")
            self.assertTrue(row["verified_commit"].startswith(row["url"] + "/commit/"))
            self.assertRegex(row["verified_commit"].split("/")[-1], r"^[a-f0-9]{40}$")

    def test_search(self):
        rows = catalog.load()
        self.assertEqual(len(rows), len(list(catalog.search(rows, []))))
        self.assertTrue(list(catalog.search(rows, ["Slaughter", "IBGE"], "livestock")))
        self.assertFalse(list(catalog.search(rows, ["no-such-research-series"])))


if __name__ == "__main__":
    unittest.main()
