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
HOTEL = "Lidotel Margarita"
PHOTO_PAGE = "https://lidotel.com/lidotel-margarita/"
PHOTO_URL = "https://lidotel.com/wp-content/uploads/2024/02/galeria_margarita_5-scaled-1.jpg"
PHOTO_SHA256 = "f3ebb6456f8e95da3b34a5ae535cf5f61dee68049bad21c3b7cb0d70c3ed9e6e"
CREDIT = '"Bar at Lidotel Margarita, Venezuela. Photo: Lidotel"'
# Numbers the section may carry, each only in its own context. Whatever digits remain
# after removing them could be an unapproved count, hotel figure or identifier.
APPROVED_NUMBER_CONTEXTS = (
    r"\+57%",
    r"\b20(?:25|26|27)-\d\d-\d\d\b",
    r"\b25 November 2026\b",
    r"\b(?:August|October) 20(?:25|26)\b",
    re.escape(PHOTO_URL),
    r"\b1600 by 1067\b",
    rf"\bsha256 {PHOTO_SHA256}\b",
)
GEOGRAPHY = ("The six Lidotel hotels in Venezuela measured on its Obenan account, combined into "
             "one figure. No hotel is compared on its own. The photograph shows the bar at Lidotel "
             "Margarita on Isla de Margarita; the record does not show whether that hotel is one "
             "of the six measured, so its caption and credit describe only the photograph and stay "
             "visually and grammatically separate from the result.")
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
        self.assertIn("Approved image: one official Lidotel photograph", quote_image)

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
        # The photographed hotel is named only where the photograph is described.
        for name in FIELDS:
            if name not in ("Quote and image status", "Geography and scope"):
                with self.subTest(field=name):
                    self.assertEqual(re.findall(r"\bLidotel [A-Z]\w*", field(name)), [])
        rest = text.replace(GEOGRAPHY, "").replace(field("Quote and image status"), "")
        self.assertEqual(re.findall(r"\bLidotel [A-Z]\w*", rest), [])
        self.assertIsNone(re.search(r"(?i)\b(?:hundred|thousand|million|doubled|tripled|half)\b",
                                    text))
        self.assertIsNone(re.search("[\\u2013\\u2014]", text))

    def test_AC_LIDOTEL_8_photo_is_the_official_bar_photo_bound_by_hash(self):
        image = field("Quote and image status")
        for item in (f"Approved image: one official Lidotel photograph of the bar at {HOTEL}",
                     f"from the hotel's gallery at {PHOTO_PAGE}", f"original {PHOTO_URL}",
                     "1600 by 1067", f"sha256 {PHOTO_SHA256}",
                     "The image file is not stored in this repository",
                     "may scale, re-encode and crop it to fit the story figure and the hub card",
                     "No other edit", f"Credit beside it: {CREDIT}, linking to {PHOTO_PAGE}",
                     f'"{HOTEL}" and "Lidotel" stay as written',
                     "It shows no person and no Lidotel logo",
                     f'Caption: "The bar at {HOTEL} on Isla de Margarita, Venezuela."',
                     'Alt text: "A long bar lit in blue, with black bar stools, globe pendant '
                     'lights and bottle shelves, and no one present."',
                     "Any other image needs its own record here"):
            self.assertIn(item, image)
        self.assertIn("checked on 2026-12-05", image)
        self.assertIn("any other image of Lidotel or any edit of the recorded photograph beyond "
                      "scaling, re-encoding and cropping", field("Prohibited details"))
        text = section()
        for stale in ("Béria", "Wikimedia", "commons.wikimedia.org", "CC BY-SA",
                      "creativecommons.org", "1480, 1840",
                      "14d7c9a4f4e2a77a609644accded9c72fa411148e49423dcc4eb41dbc91fbfaf",
                      "in 2014", "floor mat", "openly licensed"):
            with self.subTest(stale=stale):
                self.assertNotIn(stale, text)
        # The card records the asset URL, credit, caption, scope and edit terms only.
        self.assertIsNone(re.search(r"(?i)\b(?:permission|licen[cs]e[ds]?|agreement|"
                                    r"confirmed|endors\w*)\b", text))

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
