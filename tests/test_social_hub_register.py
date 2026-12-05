"""AC-TSH: The Social Hub register entry, website-only and percentages-only."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "knowledge/proof/PUBLIC_PROOF_REGISTER.md"
FIELDS = ("Status", "Name status", "Metrics status", "Quote and image status", "Approved use",
          "Public source URL", "Approved claims and metrics", "Measurement window",
          "Geography and scope", "Material limitations", "Prohibited details", "Approved by",
          "Approval recorded", "Review date")
VENUES = ["The Rooftop at The Social Hub Florence Belfiore",
          "The Social Hub Restaurant & Bar Vienna",
          "The Social Hub Berlin Restaurant & Bar"]
# Numbers the section may carry, each only in its own context. Whatever digits remain
# after removing them could be an unapproved count.
APPROVED_NUMBER_CONTEXTS = (
    r"\+(?:96|53|48|17|13|49|65)%",
    r"\b20(?:25|26|27)-\d\d-\d\d\b",
    r"\b25 November 2026\b",
    r"\b(?:January|February|March|April|May|June|July|August|September|October|November"
    r"|December) 20(?:25|26)\b",
    r"\bCC BY-SA 4\.0\b",
    r"/licenses/by-sa/4\.0/",
    r"Florian107",
)


def section():
    text = REGISTER.read_text()
    return text.split("### The Social Hub", 1)[1].split("\n## ", 1)[0]


def field(name):
    match = re.search(rf"^\| {re.escape(name)} \| (.+) \|$", section(), re.M)
    return match.group(1) if match else ""


class SocialHubRegisterTests(unittest.TestCase):
    def test_AC_TSH_1_entry_has_every_required_field(self):
        self.assertIn("### The Social Hub", REGISTER.read_text())
        for name in FIELDS:
            with self.subTest(field=name):
                self.assertTrue(field(name), f"{name} missing or empty")
        self.assertIn("`APPROVED`", field("Status"))

    def test_AC_TSH_2_use_is_the_website_story_only(self):
        use = field("Approved use")
        self.assertIn("/customers/the-social-hub/", use)
        self.assertIn("en, es, de, nl, tr, pt-BR and pt-PT", use)
        for excluded in ("decks", "PDFs", "pitches", "outreach"):
            self.assertIn(excluded, use)
        self.assertIn("Not approved", use)
        quote_image = field("Quote and image status")
        self.assertIn("Logo, customer quotation and customer photograph: `PENDING`", quote_image)

    def test_AC_TSH_3_names_exactly_three_venues(self):
        names = field("Name status")
        listed = re.search(r"three named venues: (.+?)\. Not approved", names)
        self.assertIsNotNone(listed)
        self.assertEqual(re.split(r", | and ", listed.group(1)), VENUES)
        self.assertIn("Not approved for any other Social Hub venue", names)

    def test_AC_TSH_4_percentages_are_paired_with_their_venues(self):
        claims = field("Approved claims and metrics")
        for pattern in (r"\+96% at the Florence Belfiore rooftop", r"\+53% at the Vienna",
                        r"\+48% at the Berlin",
                        r"views: \+17%, \+13% and \+49% for the same venues in that order",
                        r"direction requests \+65%", r"menu clicks more than tripled"):
            self.assertRegex(claims, pattern)
        self.assertIn("August to October 2026 compared with August to October 2025",
                      field("Measurement window"))

    def test_AC_TSH_5_no_count_or_unapproved_figure(self):
        rest = section()
        for pattern in APPROVED_NUMBER_CONTEXTS:
            rest = re.sub(pattern, "", rest)
        self.assertEqual(re.findall(r"\d+", rest), [])
        self.assertIn("percentages only", field("Metrics status"))

    def test_AC_TSH_6_photo_provenance_is_the_third_party_commons_file(self):
        image = field("Quote and image status")
        for item in ("Florian107", "CC BY-SA 4.0", "Wikimedia Commons", "ShareAlike",
                     "https://commons.wikimedia.org/wiki/File:The_Social_Hub_Vienna.jpg",
                     "cropped and resized", "third-party"):
            self.assertIn(item, image)

    def test_AC_TSH_7_approval_is_role_only_operator_authority(self):
        approved_by = field("Approved by")
        self.assertTrue(approved_by.startswith("Obenan's Head of Customer Success allowed"))
        self.assertIn("not independently checked customer consent", approved_by)
        self.assertEqual(field("Approval recorded"), "2026-12-04")
        self.assertEqual(field("Review date"), "2027-03-04")

    def test_AC_TSH_8_no_private_records(self):
        text = section()
        self.assertIsNone(re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text))
        self.assertNotIn("/Users/", text)
        self.assertNotIn("Downloads", text)
        self.assertNotIn("HubSpot", text)
        self.assertIsNone(re.search("[\\u2013\\u2014]", text))


if __name__ == "__main__":
    unittest.main()
