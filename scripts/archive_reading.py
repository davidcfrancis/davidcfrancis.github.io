"""Split the reading list for publication, leaving Git's source intact.

Month-only dates expire after six full calendar months following the posting
month. Run from the repository root, in a disposable build checkout.
"""
from datetime import date
from pathlib import Path
import calendar
import re

MONTHS = {name.lower()[:3]: i for i, name in enumerate(calendar.month_name) if i}


def expired(label, today):
    match = re.fullmatch(r'([A-Za-z]+)\.?[,]?\s+(\d{4})\.?', label.strip())
    if not match or match[1].lower()[:3] not in MONTHS:
        raise ValueError(f'Unrecognized reading date: {label!r}')
    month = MONTHS[match[1].lower()[:3]]
    return (today.year - int(match[2])) * 12 + today.month - month > 6


def split_reading(source, today):
    before, separator, notes = source.partition('\n## Notes\n')
    if not separator:
        raise ValueError('Expected a Notes heading in feed/index.qmd')
    lines = before.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith('| Added |'))
    end = start + 2
    while end < len(lines) and lines[end].startswith('|'):
        end += 1
    if any(line.strip() for line in lines[end:]):
        raise ValueError('Unexpected content between reading table and Notes')
    header = lines[start:start + 2]
    recent, old = [], []
    for row in lines[start + 2:end]:
        label = row.split('|', 2)[1].strip()
        (old if expired(label, today) else recent).append(row)

    recent_notes, old_notes = [], []
    target = None
    for paragraph in re.split(r'\n\s*\n', notes.strip()):
        if not paragraph.strip():
            continue
        match = re.match(r'^\*\*([A-Za-z]+\s+\d{4})\.\*\*', paragraph)
        if match:
            target = old_notes if expired(match[1], today) else recent_notes
        if target is None:
            raise ValueError('Start Notes with a bold month and year, e.g. **December 2026.**')
        target.append(paragraph)

    def table(rows):
        return '\n'.join(header + rows) if rows else 'No entries.'

    def note_text(paragraphs):
        return '\n\n'.join(paragraphs) if paragraphs else 'No notes.'

    current = '\n'.join(lines[:start]).rstrip() + '\n\n'
    current += '[Archive of older readings and notes](archive.qmd)\n\n'
    current += table(recent) + '\n\n## Notes\n\n' + note_text(recent_notes) + '\n'
    archive = '---\ntitle: "Reading archive"\n---\n\n'
    archive += '[Back to What I\'m reading](index.qmd)\n\n'
    archive += 'Readings and notes from more than six full months ago.\n\n'
    archive += table(old) + '\n\n## Notes\n\n' + note_text(old_notes) + '\n'
    return current, archive


if __name__ == '__main__':
    path = Path('feed/index.qmd')
    current, archive = split_reading(path.read_text(encoding='utf-8'), date.today())
    path.write_text(current, encoding='utf-8')
    path.with_name('archive.qmd').write_text(archive, encoding='utf-8')
