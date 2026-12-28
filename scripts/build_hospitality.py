"""Check an untrusted JSON brief and optionally render a private six-page draft."""
import argparse
from datetime import date
from hashlib import sha256
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = ROOT / 'templates/hospitality/pitch.typ'
APPROVED = {
    'logos/Logo_Dark.svg':
        '1ec915f8589161e990038bb7aa4bccb39c448061c093dd96949f9dfc346c9027',
    'video-previews/lpq-joost-interview.jpg':
        'a1005ea81cc3cddf91e19c857dce997023a8cfa56ba79e729a36453cf002f244',
    'video-previews/lpq-joost-interview-qr.svg':
        '23b3fab7b87f99dd9c45a4ce4b8a0f0534d19677cd4aa37e5a20e2001bac6a00',
    'product-film/obenan-concept-film-poster.jpg':
        '52550d4b36da8a7f87efcce20089f52df582795677271ca035e446d0c2dd6cbe',
    'product-film/obenan-concept-film-qr.svg':
        'e502080dc418b7e25626d6a7ed5076b9fc31d4ef11ba909b19f2b722f5b35142',
    'product-film/obenan-concept-film-720p.mp4':
        '1d1dc9d8120d892aedefb1418b6cf7596cf14c03513c5db7d8f9c7fcb4f1dee0',
}
FIELDS = ('property finding guest observed route change offer link publish verify refresh '
          'daily feedback concept frames post start owner partner first review decision sources').split()
LIMITS = {'property': 55, 'finding': 116, 'guest': 125, 'start': 100, 'link': 190,
          'concept': 99, 'offer': 88, 'decision': 140}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def clean_text(value, key, limit=200):
    require(isinstance(value, str) and value.strip() and value.isprintable(),
            f'{key}: expected one nonempty line of text')
    require(len(value) <= limit, f'{key}: shorten to {limit} characters')
    require('—' not in value and '–' not in value, f'{key}: use plain punctuation')


def check_url(value, key, training):
    clean_text(value, key, 1000)
    try:
        parsed = urlsplit(value)
        host = (parsed.hostname or '').encode('idna').decode('ascii').lower()
        port = parsed.port
    except (ValueError, UnicodeError) as error:
        raise ValueError(f'{key}: invalid host or port') from error
    labels = host.split('.')
    # Syntax checks only. The operator verifies the destination and redirects.
    require(parsed.scheme == 'https' and parsed.username is None and not parsed.netloc.endswith(':')
            and port in (None, 443) and not any(c.isspace() for c in value) and chr(92) not in value
            and len(host) <= 253 and len(labels) >= 2
            and all(re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', label) for label in labels)
            and re.fullmatch(r'[a-z]{2,63}|xn--[a-z0-9-]+', labels[-1])
            and labels[-1] not in ('local', 'localhost', 'internal', 'invalid', 'test', 'onion', 'arpa'),
            f'{key}: expected a public HTTPS page')
    require(training == host.endswith('.example'), f'{key}: training requires .example links only')


def validate(data, training):
    require(isinstance(data, dict), 'Expected one brief object')
    extras = set(data) - set(FIELDS)
    require(not extras, 'Unexpected fields: ' + ', '.join(sorted(extras)))
    for key in FIELDS:
        if key not in ('frames', 'sources'):
            clean_text(data.get(key), key, LIMITS.get(key, 200))
    require('?' not in data['start'], 'start: name a starting plan, not a question')
    check_url(data['link'], 'link', training)
    frames = data.get('frames')
    require(isinstance(frames, list) and len(frames) == 3, 'frames: supply three shots')
    for frame in frames:
        clean_text(frame, 'frames', 110)
    sources = data.get('sources')
    require(isinstance(sources, list) and sources, 'sources: dated evidence required')
    for item in sources:
        require(isinstance(item, dict) and set(item) == {'date', 'url', 'fact'},
                'sources: each needs date, url and fact')
        check_url(item['url'], 'sources.url', training)
        clean_text(item['fact'], 'sources.fact', 700)
        clean_text(item['date'], 'sources.date', 10)
        when = date.fromisoformat(item['date'])
        require(item['date'] == when.isoformat() and when <= date.today(),
                'sources.date: use the actual observation date')
    facts = [s['fact'].casefold() for s in sources if s['url'] == data['link']]
    require(facts, 'link: missing from sources')
    # A consistency check only. A reviewer still needs to open the destination.
    title = data['offer'].strip().casefold()
    pattern = r'(?<!\w)' + re.escape(title) + r'(?!\w)'
    require(title and any(re.search(pattern, fact) for fact in facts),
            'offer: check the destination and document its exact title in the matching source')


def render(data, output, training):
    dest = output.resolve()
    require(dest.suffix.lower() == '.pdf' and ROOT not in dest.parents
            and not output.is_symlink() and not dest.exists() and dest.parent.is_dir(),
            'output: choose a new PDF in an existing private directory outside the repository')
    for tool in ('typst', 'pdfinfo'):
        require(shutil.which(tool), 'Missing ' + tool + '. Keep the checked draft for review.')
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        # Keep supplied content out of the source tree, command line and template code.
        shutil.copyfile(LAYOUT, folder / 'pitch.typ')
        for path, digest in APPROVED.items():
            source = ROOT / 'assets' / path
            content = source.read_bytes()
            require(sha256(content).hexdigest() == digest, f'Unapproved asset: {path}')
            if source.suffix != '.mp4':
                (folder / source.name).write_bytes(content)
        dates = sorted(s['date'] for s in data['sources'])
        data = {**data, 'period': dates[0] if dates[0] == dates[-1] else f'{dates[0]} to {dates[-1]}'}
        (folder / 'brief.json').write_text(json.dumps({**data, 'training': training}))
        subprocess.run(['typst', 'compile', 'pitch.typ', 'proof.pdf'], cwd=folder, check=True)
        pdf = folder / 'proof.pdf'
        info = subprocess.check_output(['pdfinfo', str(pdf)], text=True)
        require('6' == next((line.split()[-1] for line in info.splitlines()
                             if line.startswith('Pages:')), None),
                'Unexpected page count. Shorten the copy and render again.')
        fd = os.open(dest, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, 'wb') as out:
            out.write(pdf.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('brief', type=Path)
    parser.add_argument('--training', action='store_true', help='fictional .example fixtures only')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--out', type=Path)
    args = parser.parse_args()
    try:
        if not args.training:
            require(ROOT not in args.brief.resolve().parents, 'Keep the private brief outside this repository')
        data = json.loads(args.brief.read_text(encoding='utf-8'))
        validate(data, args.training)
        if args.out:
            render(data, args.out, args.training)
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        parser.error(str(error))
    print('Draft only. Independent review of evidence, permissions and rendered pages required.')


if __name__ == '__main__':
    main()
