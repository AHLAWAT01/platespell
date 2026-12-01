"""Builds ../index.html (standalone page for GitHub Pages) from template.html + auto.json."""
from pathlib import Path
here = Path(__file__).parent
body = (here / 'template.html').read_text(encoding='utf-8').replace('__AUTO__', (here / 'auto.json').read_text(encoding='utf-8'))
head_end = body.index('</style>') + len('</style>')
page = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<meta name="description" content="Find the choice number that makes your Indian number plate spell a word.">\n'
        + body[:head_end] +
        '\n<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n</head>\n<body>\n'
        + body[head_end:] + '\n</body>\n</html>\n')
(here.parent / 'index.html').write_text(page, encoding='utf-8', newline='\n')
print('built index.html', len(page), 'bytes')
