"""Agency operator contract. Real venues and generated material stay outside this tree."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/build_hospitality.py'
EXAMPLE = ROOT / 'examples/pottery-stay.json'
GUIDE = 'HOSPITALITY_PITCH.md'


class HospitalityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name).resolve()

    def run_build(self, data, *args):
        path = self.work / 'brief.json'
        path.write_text(json.dumps(data))
        return subprocess.run([sys.executable, str(SCRIPT), str(path), *args],
                              capture_output=True, text=True, cwd=self.work)

    def test_operator_can_follow_just_one_route(self):
        for name in ['README.md', 'START_HERE.md', 'CLAUDE.md']:
            with self.subTest(name=name):
                self.assertIn(GUIDE, (ROOT / name).read_text())
        rows = (ROOT / 'knowledge/TASK_ROUTER.md').read_text().splitlines()
        pitch = next(row for row in rows if row.startswith('| New pitch |'))
        self.assertIn(GUIDE, pitch)
        self.assertIn('FO', pitch)
        for previous in ['Reporting', 'Upsell', 'Proposal', 'Decision pack']:
            self.assertNotIn(GUIDE, next(r for r in rows if r.startswith('| ' + previous + ' |')))

    def test_rehearsal_is_deliberate(self):
        data = json.loads(EXAMPLE.read_text())
        self.assertNotEqual(self.run_build(data, '--check').returncode, 0)
        checked = self.run_build(data, '--check', '--training')
        self.assertEqual(checked.returncode, 0, checked.stderr)
        self.assertIn('review', checked.stdout.lower())

    def test_missing_or_unusable_evidence_and_unapproved_proof_fail(self):
        for field, value in [('finding', ''), ('guest', None), ('change', ' '),
                             ('frames', ['first']), ('sources', []), ('sources', ['link']),
                             ('link', 'javascript:open()'), ('link', 'https://x:y@hotel.test'),
                             ('link', 'https://hotel.test/\nabc'), ('proof', 'website-only'),
                             ('review', '  '), ('start', 'Shall we start?')]:
            with self.subTest(field=field):
                data = json.loads(EXAMPLE.read_text())
                data[field] = value
                result = self.run_build(data, '--training', '--check')
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(field, result.stderr)
                self.assertNotIn('Traceback', result.stderr)

    def test_text_export_works_without_a_repository_reader(self):
        blob = subprocess.check_output([sys.executable, str(ROOT / 'scripts/hospitality_packet.py')],
                                       text=True, cwd=self.work)
        for part in ('knowledge/engagement/' + GUIDE, 'knowledge/engagement/HOSPITALITY_REVIEW.md',
                     'knowledge/product/FEATURES_OVERVIEW.md', 'examples/pottery-stay.json',
                     'knowledge/proof/LE_PAIN_QUOTIDIEN.md', 'AGENTS.md'):
            self.assertIn((ROOT / part).read_text(), blob)
        self.assertNotIn(str(ROOT), blob)
        self.assertNotIn('tests/test_', blob)

    def test_public_links_and_dates(self):
        def real(url):
            data = json.loads(EXAMPLE.read_text())
            data['link'] = url
            for item in data['sources']:
                item['url'] = url
            return data
        self.assertEqual(self.run_build(real('https://www.obenan.ai/'), '--check').returncode, 0)
        for bad in ['127.0.0.1', 'a.b:bad', 'x.local', 'foo..com', 'x.example.', 'a.com:65536',
                    '169.254.169.254', 'bad%2fhost.com', 'x.test', '127.1', 'x.localhost', 'site.invalid']:
            with self.subTest(host=bad):
                result = self.run_build(real('https://' + bad + '/'), '--check')
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('link', result.stderr)

    def test_a_real_link_to_a_different_offer_is_not_proof(self):
        data = json.loads(EXAMPLE.read_text())
        data['sources'][0]['fact'] = 'The calendar mentions ' + data['offer']
        data['sources'][1]['fact'] = 'Our room-only deal has a direct booking link.'
        result = self.run_build(data, '--training', '--check')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('offer', result.stderr)

    def test_the_full_title_including_a_season_is_required(self):
        data = json.loads(EXAMPLE.read_text())
        data['offer'] = 'Clay Weekend, summer special'
        data['sources'][1]['fact'] = 'Our Clay Weekend, winter special is open for booking.'
        self.assertNotEqual(self.run_build(data, '--training', '--check').returncode, 0)
        data['sources'][1]['fact'] = 'Our Clay Weekend, summer special is open for booking.'
        self.assertEqual(self.run_build(data, '--training', '--check').returncode, 0)

    @unittest.skipUnless(all(shutil.which(x) for x in ('typst', 'pdftotext', 'pdfinfo')),
                         'PDF integration needs Typst and Poppler')
    def test_owner_only_uses_the_venues_existing_material(self):
        data = json.loads(EXAMPLE.read_text())
        data['partner'] = 'Owner-led'
        data['feedback'] = 'Use recurring guest questions to update the class description.'
        data['review'] = 'Compare profile clicks and booking links with the hotel’s records after 30 days.'
        data['frames'] = ['Use the class calendar.', 'Show the class times.', 'Link to the stay.']
        path = self.work / 'owner.pdf'
        result = self.run_build(data, '--training', '--out', str(path))
        self.assertEqual(result.returncode, 0, result.stderr)
        pages = subprocess.check_output(['pdftotext', str(path), '-'], text=True).split('\f')
        for label in ('Website', 'Profile', 'Booking'):
            self.assertIn(label, pages[3])
        # The approved dashboard URL contains the word 'film'.
        owner_copy = ' '.join(pages).partition('Obenan dashboard preview')[0]
        self.assertNotRegex(owner_copy.casefold(), r'creator|film|shoot')

    def test_require_the_selected_link_in_dated_sources(self):
        for key, value in [('url', 'https://different.example/'), ('date', '2026-02-31'), ('fact', '')]:
            with self.subTest(key=key):
                data = json.loads(EXAMPLE.read_text())
                for source in data['sources']:
                    source[key] = value
                self.assertNotEqual(self.run_build(data, '--check', '--training').returncode, 0)

    def test_output_must_be_new_and_private(self):
        data = json.loads(EXAMPLE.read_text())
        file = self.work / 'preserve.pdf'
        file.write_text('prior')
        for target in [file, ROOT / 'out' / 'should-not-write.pdf']:
            result = self.run_build(data, '--training', '--out', str(target))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('output', result.stderr)
        self.assertEqual(file.read_text(), 'prior')

    @unittest.skipUnless(shutil.which('typst') and shutil.which('pdftotext') and
                         shutil.which('pdfinfo'), 'PDF integration needs Typst and Poppler')
    def test_pdf_places_finding_on_cover_and_proof_before_start(self):
        data = json.loads(EXAMPLE.read_text())
        data['guest'] = 'Hotel by the sea? #panic("copy is data")'
        path = self.work / 'review.pdf'
        data['sources'][1]['date'] = '2026-10-10'
        mask = os.umask(0o022)
        try:
            result = self.run_build(data, '--training', '--out', str(path))
        finally:
            os.umask(mask)
        self.assertEqual(result.returncode, 0, result.stderr)
        pages = subprocess.check_output(['pdftotext', str(path), '-'], text=True).split('\f')
        pages = [' '.join(unicodedata.normalize('NFKC', page).split()) for page in pages if page.strip()]
        self.assertEqual(len(pages), 6)
        for key in ['finding', 'change']:
            self.assertIn(data[key], pages[0])
        self.assertIn('2026-10-10 to 2026-10-12', pages[0])
        self.assertIn('Obenan dashboard preview', pages[-1])
        self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        self.assertIn('48 hours', pages[2])
        self.assertIn('Joost Vastenavondt', pages[-2])
        self.assertIn('213', pages[-2])
        self.assertIn(data['start'], pages[-1])
        urls = subprocess.check_output(['pdfinfo', '-url', str(path)], text=True)
        self.assertGreaterEqual(urls.count('vxrYXjTXJp4&t=144s'), 3)
        self.assertIn(data['link'], urls)
        self.assertIn('obenan-concept-film-720p.mp4', urls)
