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
PHOTO_TITLE = "Lidotel Hotel in Porlamar, Margarita Island"
PHOTO_FILE = ("https://commons.wikimedia.org/wiki/"
              "File:Lidotel_Hotel_in_Porlamar,_Margarita_Island.jpg")
PHOTO_SHA256 = "14d7c9a4f4e2a77a609644accded9c72fa411148e49423dcc4eb41dbc91fbfaf"
# Numbers the section may carry, each only in its own context. Whatever digits remain
# after removing them could be an unapproved count, hotel figure or identifier.
APPROVED_NUMBER_CONTEXTS = (
    r"\+57%",
    r"\b20(?:25|26|27)-\d\d-\d\d\b",
    r"\b25 November 2026\b",
    r"\b(?:August|October) 20(?:25|26)\b",
    r"\b2014-04-19\b",
    r"\bin 2014\b",
    r"CC BY-SA 3\.0",
    r"/licenses/by-sa/3\.0/",
    r"\(0, 0, 1480, 1840\) of the 3471 by 2408 original",
    rf"\bsha256 {PHOTO_SHA256}\b",
)
GEOGRAPHY = ("The six Lidotel hotels in Venezuela measured on its Obenan account, combined into "
             "one figure. No hotel is compared on its own. The photograph shows Lidotel's hotel on "
             "Isla de Margarita; the record does not show whether that hotel is one of the six "
             "measured, so its caption describes only the photograph and stays visually and "
             "grammatically separate from the result.")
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
        self.assertIn("Approved image: a crop of the third-party photograph", quote_image)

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
        # Outside the photograph's own title, the group name never runs into a hotel name.
        rest = text.replace(PHOTO_TITLE, "").replace(PHOTO_FILE, "")
        self.assertEqual(re.findall(r"\bLidotel [A-Z]\w*", rest), [])
        self.assertIsNone(re.search(r"(?i)\b(?:hundred|thousand|million|doubled|tripled|half)\b",
                                    text))
        self.assertIsNone(re.search("[\\u2013\\u2014]", text))

    def test_AC_LIDOTEL_8_photo_is_the_logo_free_crop_with_full_attribution(self):
        image = field("Quote and image status")
        for item in (f'"{PHOTO_TITLE}" by Béria Lima de Rodríguez', "Wikimedia Commons",
                     PHOTO_FILE, "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
                     "https://commons.wikimedia.org/wiki/User:Beria",
                     f'"{PHOTO_TITLE}. Photo: Béria L. Rodríguez @ Wikimedia Commons, cropped. '
                     'CC BY-SA 3.0"',
                     "(0, 0, 1480, 1840) of the 3471 by 2408 original",
                     "no other edits; the website may scale it for display",
                     "the website story change adds it, and that file must match "
                     f"sha256 {PHOTO_SHA256}",
                     "no wordmark, logo, sign, text or person",
                     "same CC BY-SA 3.0 licence", "no further restriction",
                     'In every locale the title, "Béria L. Rodríguez @ Wikimedia Commons" and '
                     '"CC BY-SA 3.0" stay as written',
                     "the notice that the photograph was cropped is never dropped",
                     "not on customer approval",
                     "nothing on the page suggests the photographer endorses Obenan"):
            self.assertIn(item, image)
        # The only mention of endorsement is that denial.
        self.assertEqual(len(re.findall(r"(?i)endors", section())), 1)

    def test_AC_LIDOTEL_9_six_measured_hotels_and_photo_kept_apart_from_result(self):
        names = field("Name status")
        self.assertIn("six Lidotel hotels in Venezuela measured on its Obenan account", names)
        self.assertIn("not the group's total number of hotels", names)
        self.assertNotIn("its six hotels", section())
        # Membership of the photographed hotel stays unstated, so the field is pinned whole.
        self.assertEqual(field("Geography and scope"), GEOGRAPHY)
        rest = section().replace(GEOGRAPHY, "")
        self.assertIsNone(re.search(r"(?i)\b(?:one of|among|part of|in|within|belongs? to|"
                                    r"included in)\s+(?:the\s+|its\s+|our\s+)?six\b", rest))
        self.assertIn("linking the photographed hotel to the result", field("Prohibited details"))


if __name__ == "__main__":
    unittest.main()
