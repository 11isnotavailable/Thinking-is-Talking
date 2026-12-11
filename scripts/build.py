"""Build the static project page and repository README from the editorial copy."""
from pathlib import Path
import html
import re
import xml.etree.ElementTree as ET

import markdown

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / 'content/project-page.md').read_text()
SITE = 'https://11isnotavailable.github.io/Thinking-is-Talking/'


def figure(asset, title, extra=''):
    stem = f'assets/figures/{asset}'
    box = ET.parse(ROOT / (stem + '.svg')).getroot().attrib['viewBox'].split()
    width, height = box[2:]
    loading = 'eager' if extra == 'hero-figure' else 'lazy'
    return f'''<figure class="paper-figure {extra}">
      <button class="figure-image" type="button" data-zoom="{stem}.svg" data-pdf="{stem}.pdf" data-title="{html.escape(title)}" aria-label="Expand: {html.escape(title)}">
        <img src="{stem}.svg" width="{width}" height="{height}" alt="{html.escape(title)}" loading="{loading}" decoding="async">
      </button>
      <figcaption><span>{title}</span><a href="{stem}.pdf" target="_blank" rel="noopener">Vector PDF</a></figcaption>
    </figure>'''


matrix = '''<div class="matrix-explorer">
  <div class="figure-toolbar"><div role="tablist" aria-label="Compatibility matrix metric">
    <button id="tab-accuracy" role="tab" aria-selected="true" aria-controls="matrix-panel" data-matrix="figure-05-compatibility" data-title="Accuracy">Accuracy</button>
    <button id="tab-gain" role="tab" aria-selected="false" aria-controls="matrix-panel" tabindex="-1" data-matrix="figure-10-gain" data-title="Message Gain">Message Gain</button>
    <button id="tab-recovery" role="tab" aria-selected="false" aria-controls="matrix-panel" tabindex="-1" data-matrix="figure-11-recovery" data-title="Information Recovery">Information Recovery</button>
  </div><span class="figure-hint">Select the figure to expand</span></div>
  <div id="matrix-panel" role="tabpanel" aria-labelledby="tab-accuracy">''' + figure('figure-05-compatibility', 'Communication compatibility · Accuracy') + '</div></div>'

replacements = [
    ('HERO FIGURE:', figure('figure-01-native', 'Native latent communication', 'hero-figure')),
    ('FIGURE: Paper Figure 3', figure('figure-03-transfer', 'Controlled information transfer', 'compact-figure')),
    ('PRIMARY FIGURE: Paper Figure 5', matrix),
    ('SUPPORTING FIGURE:', figure('figure-04-depth', 'Communication through a fixed receiver interface') + '<details class="supporting"><summary>Explore communication beyond the default recurrence depth</summary>' + figure('figure-06-extension', 'Communication up to 12 sender iterations', 'compact-figure') + '</details>'),
    ('FIGURES: Paper Figure 2', '<div class="figure-pair">' + figure('figure-02-interfaces', 'Recurrent interface designs') + figure('figure-07-architectures', 'State-only communication across architectures') + '</div>'),
    ('PRIMARY FIGURE: Paper Figure 8', figure('figure-08-efficiency', 'Reasoning performance–efficiency trade-offs', 'efficiency-figure')),
]

body = SOURCE
for marker, replacement in replacements:
    pattern = r'<!--\s*' + re.escape(marker) + r'.*?-->'
    body, n = re.subn(pattern, lambda _: replacement, body, flags=re.S)
    assert n == 1, (marker, n)
body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
rendered = markdown.markdown(body, extensions=['tables', 'fenced_code', 'attr_list'])
parts = re.split(r'(?=<h2>)', rendered)
header_copy = parts[0]
notice = re.search(r'<blockquote>\s*(.*?)\s*</blockquote>', header_copy, flags=re.S)
assert notice, 'Research update must appear after the header links and before the main text.'
notice_body = re.sub(r'<p><strong>(.*?)</strong></p>', r'<h2 id="research-update-title">\1</h2>', notice.group(1), count=1)
header_copy = header_copy[:notice.start()] + header_copy[notice.end():]
hero = '<header class="hero">' + header_copy + '</header>'
hero += '<aside class="research-update" aria-labelledby="research-update-title">' + notice_body + '</aside>'
ids = ['idea', 'information', 'compatibility', 'reasoning', 'outlook', 'citation']
assert len(parts) - 1 == len(ids)
sections = []
for ident, section in zip(ids, parts[1:]):
    section = section.replace('<table>', '<div class="table-scroll"><table>').replace('</table>', '</table></div>')
    if ident == 'citation':
        section = section.replace('<pre>', '<div class="citation-box"><button class="copy-button" type="button">Copy BibTeX</button><pre>', 1).replace('</pre>', '</pre><span class="copy-status" role="status" aria-live="polite"></span></div>', 1)
    sections.append(f'<section id="{ident}" class="content-section">{section}</section>')

document = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thinking is Talking · Native Latent Communication</title>
<meta name="description" content="Looped Transformers natively support latent communication. Discover how independent model instances exchange recurrent states without additional training or representation alignment.">
<meta name="theme-color" content="#176574">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website"><meta property="og:title" content="Thinking is Talking">
<meta property="og:description" content="Looped Transformers Natively Support Latent Communication">
<meta property="og:url" content="{SITE}"><meta property="og:image" content="{SITE}assets/figures/figure-01-native.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css"><script src="assets/site.js" defer></script>
</head><body>
<a class="skip-link" href="#main">Skip to content</a>
<nav class="site-nav" aria-label="Main navigation"><div class="nav-inner">
<a class="brand" href="#">Thinking is Talking<span class="brand-dot" aria-hidden="true">.</span></a>
<div class="nav-links"><a href="#information">Evidence</a><a href="#compatibility">Architecture</a><a href="#reasoning">Reasoning</a><a href="https://arxiv.org/abs/2612.16395" class="nav-paper">Read the paper</a></div>
</div></nav>
<main id="main">{hero}{''.join(sections)}</main>
<footer><p>Thinking is Talking · Jiaheng Chen · 2026</p><p><a href="https://arxiv.org/abs/2612.16395">arXiv</a><a href="https://github.com/11isnotavailable/Thinking-is-Talking">GitHub</a></p></footer>
<dialog class="lightbox" aria-labelledby="lightbox-title">
<div class="lightbox-toolbar"><h2 id="lightbox-title">Figure</h2><div class="lightbox-actions"><label>Zoom <input type="range" min="100" max="250" step="25" value="100" aria-label="Figure zoom"></label><a class="lightbox-pdf" href="#" target="_blank" rel="noopener">Vector PDF</a><button type="button" class="close-lightbox" aria-label="Close enlarged figure">Close</button></div></div>
<div class="lightbox-scroll"><img alt=""></div></dialog>
</body></html>'''
(ROOT / 'index.html').write_text(document)

readme = SOURCE
readme_map = [
    ('HERO FIGURE:', 'figure-01-native', 'Native latent communication'),
    ('FIGURE: Paper Figure 3', 'figure-03-transfer', 'Controlled information transfer'),
    ('PRIMARY FIGURE: Paper Figure 5', 'figure-05-compatibility', 'Sender–receiver compatibility matrices'),
    ('SUPPORTING FIGURE:', 'figure-04-depth', 'Cross-depth communication'),
    ('FIGURES: Paper Figure 2', 'figure-02-interfaces', 'Recurrent interface designs'),
    ('PRIMARY FIGURE: Paper Figure 8', 'figure-08-efficiency', 'Reasoning performance–efficiency trade-offs'),
]
for marker, asset, title in readme_map:
    value = f'![{title}](assets/figures/{asset}.svg)'
    if marker.startswith('FIGURES:'):
        value += '\n\n![State-only communication](assets/figures/figure-07-architectures.svg)'
    readme = re.sub(r'<!--\s*' + re.escape(marker) + r'.*?-->', lambda _: value, readme, flags=re.S)
readme = re.sub(r'<!--.*?-->', '', readme, flags=re.S)
readme = readme.replace('[Paper](', f'[Project page]({SITE}) · [Paper](', 1)
(ROOT / 'README.md').write_text(readme.strip() + '\n')
(ROOT / '.nojekyll').write_text('')
print('Built index.html and README.md from the approved editorial copy.')
