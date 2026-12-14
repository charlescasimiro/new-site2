"""
Prévia local do site (opcional).
O GitHub Pages monta o site sozinho; este script só serve para você ver o
resultado no seu computador antes de publicar.

Uso:  python preview.py      ->  abra _preview/index.html no navegador
"""
import re, glob, os, datetime

here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, '_preview')
os.makedirs(out, exist_ok=True)
read = lambda p: open(os.path.join(here, p), encoding='utf-8').read()
layout = read('_layouts/default.html')

for path in glob.glob(os.path.join(here, '*.html')):
    src = open(path, encoding='utf-8').read()
    m = re.match(r'---\s*\n(.*?)\n---\s*\n', src, re.S)
    if not m:
        continue
    meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', m.group(1), re.M))
    page = layout.replace('{{ content }}', src[m.end():])
    page = re.sub(r'{%\s*include\s+(\S+)\s*%}', lambda k: read('_includes/' + k.group(1)), page)
    page = page.replace('{{ page.title }}', meta.get('title', ''))
    page = page.replace('{{ page.section }}', meta.get('section', ''))
    page = page.replace('{{ site.description }}', '')
    page = re.sub(r'{{\s*site\.time[^}]*}}', datetime.date.today().strftime('%B %Y'), page)
    # na prévia, os arquivos ficam em _preview/: ajusta os caminhos
    page = page.replace('<head>', '<head>\n  <base href="../">', 1)
    page = re.sub(r'href="([A-Za-z0-9_]+\.html)', r'href="_preview/\1', page)
    open(os.path.join(out, os.path.basename(path)), 'w', encoding='utf-8').write(page)
    print('ok', os.path.basename(path))
print('Abra _preview/index.html no navegador.')
