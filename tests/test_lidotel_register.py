"""AC-LIDOTEL: Lidotel register entry, website-only, one aggregate percentage."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "knowledge/proof/PUBLIC_PROOF_REGISTER.md"
FIELDS = ("Status", "Name status", "Metrics status", "Quote and image status", "Approved use",
          "Public source URL", "Approved claims and metrics", "Measurement window",
          "Geography and scope", "Material limitations", "Prohibited details", "Approved by",
          "Approval recorded", "Review date")
# Numbers the section may carry, each only in its own context. Whatever digits remain
# after removing them could be an unapproved count, hotel figure or identifier.
APPROVED_NUMBER_CONTEXTS = (
    r"\+57%",
    r"\b20(?:25|26|27)-\d\d-\d\d\b",
    r"\b25 November 2026\b",
    r"\b(?:August|October) 20(?:25|26)\b",
)
APPROVED_USE = ("The Obenan website customer story at /customers/lidotel/ in en, es, de, nl, tr, "
                "pt-BR and pt-PT, and its entry on the /customers/ hub. Not approved for sales "
                "decks, PDFs, pitches, proposals, outreach or any other surface until Seven "
                "records a wider approval here.")


def section():
    text = REGISTER.read_text()
    return re.split(r"\n#{2,3} ", text.split("\n### Lidotel\n", 1)[1], maxsplit=1)[0]


def field(name):
    match = re.search(rf"^\| {re.escape(name)} \| (.+) \|$", section(), re.M)
    return match.group(1) if match else ""


class LidotelRegisterTests(unittest.TestCase):
    def test_AC_LIDOTEL_1_entry_has_every_required_field(self):
        self.assertIn("\n### Lidotel\n", REGISTER.read_text())
        for name in FIELDS:
            with self.subTest(field=name):
                self.assertTrue(field(name), f"{name} missing or empty")
        self.assertEqual(field("Status"),
                         "`APPROVED` for the website story only, with one aggregate percentage")

    def test_AC_LIDOTEL_2_use_is_the_website_story_only(self):
        self.assertEqual(field("Approved use"), APPROVED_USE)
        quote_image = field("Quote and image status")
        self.assertIn("Logo, customer quotation and customer photograph: not approved", quote_image)
        self.assertIn("No image is approved yet", quote_image)

    def test_AC_LIDOTEL_3_the_only_metric_is_the_aggregate_57(self):
        claims = field("Approved claims and metrics")
        self.assertRegex(claims, r"six Lidotel hotels taken together: \+57%")
        self.assertEqual(set(re.findall(r"\d+(?:[.,]\d+)?\s?%", section())), {"57%"})
        self.assertIn("one whole-number percentage only", field("Metrics status"))
        self.assertIn("August to October 2026 compared with August to October 2025",
                      field("Measurement window"))

    def test_AC_LIDOTEL_4_no_count_or_unapproved_figure(self):
        rest = section()
        for pattern in APPROVED_NUMBER_CONTEXTS:
            rest = re.sub(pattern, "", rest)
        self.assertEqual(re.findall(r"\d+", rest), [])

    def test_AC_LIDOTEL_5_limits_rule_out_extra_claims(self):
        limits = field("Material limitations")
        for phrase in ("used Obenan in both windows", "not a comparison of before and with Obenan",
                       "not a controlled test", "does not prove Obenan caused",
                       "not an average of hotel results", "does not mean every hotel grew"):
            self.assertIn(phrase, limits)
        prohibited = field("Prohibited details")
        for phrase in ("Any actual count", "per-hotel figure", "profile views",
                       "review reply rate", "fractional percentage", "account identifiers",
                       "raw dashboard exports"):
            self.assertIn(phrase, prohibited)

    def test_AC_LIDOTEL_6_approval_is_operator_authority(self):
        approved_by = field("Approved by")
        self.assertTrue(approved_by.startswith("Seven, direct instruction on 2026-12-05"))
        self.assertIn("not independently checked customer consent", approved_by)
        self.assertEqual(field("Approval recorded"), "2026-12-05")
        self.assertEqual(field("Review date"), "2027-03-05")

    def test_AC_LIDOTEL_7_no_private_records(self):
        text = section()
        self.assertIsNone(re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text))
        for private in ("/Users/", "Downloads", "HubSpot"):
            self.assertNotIn(private, text)
        # The group name never runs into a hotel or place name.
        self.assertEqual(re.findall(r"\bLidotel [A-Z]\w*", text), [])
        self.assertIsNone(re.search(r"(?i)\b(?:hundred|thousand|million|doubled|tripled|half)\b",
                                    text))
        self.assertIsNone(re.search("[\\u2013\\u2014]", text))


if __name__ == "__main__":
    unittest.main()
