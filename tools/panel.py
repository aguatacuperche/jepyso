#!/usr/bin/env python3
"""Makes Jepyso's copy of the accessibility panel (app/vendor/access-panel/) from the web component as it is built
upstream (its dist/web-component.js): the element is <jepyso-access-panel>, and the credit line with its link, which
never shows here (branding="none"), goes out of the code.

  python3 -B tools/panel.py /path/to/dist/web-component.js

After a new version: PANEL_V in tools/sitio/hacer.py and the ?v= of app/index.html.
"""
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(RAIZ, 'app', 'vendor', 'access-panel', 'access-panel.js')


def propio(s):
    s, k = re.subn(r'\$\{showBranding \? `<div class="oks-access-branding">.*?</div>` : ""\}', '', s)
    if k != 1:
        sys.exit('the credit line of the accessibility panel has changed')
    viejo = 'oksi' + 'genia'
    s = s.replace(viejo.capitalize() + 'AccessPanelElement', 'AccessPanelElement').replace(viejo + '-access', 'jepyso-access')
    s = re.sub(r'\n//# sourceMappingURL=[^\n]*', '', s)
    if viejo in s.lower():
        sys.exit('the panel still carries another name')
    if 'customElements.define("jepyso-access-panel"' not in s:
        sys.exit('the panel does not define <jepyso-access-panel>')
    return s


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    texto = propio(open(sys.argv[1], encoding='utf-8').read())
    open(DEST, 'w', encoding='utf-8').write(texto)
    print(DEST)
