#!/usr/bin/env python3
"""Validate HTML tag balance."""
import re, sys

from pathlib import Path
html_path = Path(__file__).resolve().parent / 'index.html'
with open(html_path, encoding='utf-8') as f:
    html = f.read()

stack = []
issues = []
void = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
tags = re.findall(r'<(\/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?>', html)
for closing, name in tags:
    if name.lower() in void: continue
    if closing:
        if stack and stack[-1].lower() == name.lower():
            stack.pop()
        elif name.lower() in [s.lower() for s in stack]:
            while stack and stack[-1].lower() != name.lower():
                stack.pop()
            if stack: stack.pop()
        else:
            issues.append('Unexpected </' + name + '>')
    else:
        stack.append(name)

print('Total tags:', len(tags))
print('Unclosed:', stack if stack else 'none')
print('Issues:', issues if issues else 'none')
print('Has <html>:', '<html' in html)
print('Has </html>:', '</html>' in html)
print('Has <head>:', '<head' in html)
print('Has </head>:', '</head>' in html)
print('Has <body>:', '<body' in html)
print('Has </body>:', '</body>' in html)
print()
for sec in ['home', 'menu', 'why', 'safety', 'testimonials', 'collaboration', 'how-to-order', 'contact']:
    anchor = 'href="#' + sec + '"'
    ident = 'id="' + sec + '"'
    print('#' + sec + ':', 'anchor=' + str(anchor in html), 'id=' + str(ident in html))
