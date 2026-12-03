#!/usr/bin/env python3
"""Inserisce header e footer comuni in tutte le pagine del sito.

Uso:  python3 _strumenti/build.py
Ogni pagina contiene i segnaposto <!-- HEADER -->…<!-- /HEADER --> e
<!-- FOOTER -->…<!-- /FOOTER -->: il contenuto tra i segnaposto viene rigenerato.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEDE = sorted(p.name for p in ROOT.glob("scheda-*.html"))   # schede prodotto generate da genera_schede.py
PAGES = ["index.html", "elettroniche.html", "diffusori.html", "sorgenti.html", "caraudio.html", "impianti.html", "contatti.html", "richiesta.html"] + SCHEDE
PRODOTTI = ["elettroniche.html", "diffusori.html", "sorgenti.html", "caraudio.html"] + SCHEDE
# amplificatori.html, esterno.html e home-cinema.html sono solo rimandi alle nuove pagine (vecchi link)
LOGO = ('<img src="https://www.extrasound.it/wp-content/uploads/logo-rosso-bianco-extrasound.png" alt="Extrasound" width="500" height="76">'
        '<span class="logo-b2b">B2B</span>')

GRUNGE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <filter id="grunge" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="1.4 0.09" numOctaves="2" seed="7" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.7 1.95" result="mask"/>
    <feComposite in="SourceGraphic" in2="mask" operator="in"/>
  </filter>
</svg>'''

def cur(page, target):
    return ' aria-current="page"' if page == target else ''

def header(page):
    in_prod = page in PRODOTTI
    return f'''{GRUNGE}
<canvas class="bg-waves" aria-hidden="true"></canvas>
<header class="site-header">
  <a class="logo" href="index.html" aria-label="Extrasound B2B, home">{LOGO}</a>
  <button class="menu-toggle" aria-expanded="false" aria-controls="menu" aria-label="Apri il menu"><span></span><span></span></button>
  <nav id="menu" class="main-menu" aria-label="Menu principale">
    <div class="has-sub{' is-current' if in_prod else ''}">
      <button class="sub-toggle" aria-expanded="false" aria-controls="sub-prodotti">Prodotti<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
      <div class="submenu" id="sub-prodotti">
        <div class="sub-grp">
          <div class="sub-row"><a href="elettroniche.html"{cur(page, "elettroniche.html")}>Elettroniche</a><button class="sub-exp" type="button" aria-expanded="false" aria-controls="sg-el" aria-label="Mostra le sottocategorie di Elettroniche"><svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button></div>
          <div class="sub-3" id="sg-el" hidden>
          <a class="sub-2" href="elettroniche.html#linea=Z">Uscita a impedenza</a>
          <a class="sub-2" href="elettroniche.html#linea=V">Uscita a tensione costante 70/100 V</a>
          </div>
        </div>
        <div class="sub-grp">
          <div class="sub-row"><a href="diffusori.html"{cur(page, "diffusori.html")}>Diffusori</a><button class="sub-exp" type="button" aria-expanded="false" aria-controls="sg-di" aria-label="Mostra le sottocategorie di Diffusori"><svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button></div>
          <div class="sub-3" id="sg-di" hidden>
          <a class="sub-2" href="diffusori.html#linea=Z">A impedenza</a>
          <a class="sub-2" href="diffusori.html#linea=V">A tensione costante 70/100 V</a>
          </div>
        </div>
        <a href="sorgenti.html"{cur(page, "sorgenti.html")}>Sorgenti</a>
        <a href="caraudio.html"{cur(page, "caraudio.html")}>Car audio</a>
      </div>
    </div>
    <a href="impianti.html" class="menu-link"{cur(page, "impianti.html")}>Impianti tipo</a>
    <a href="https://www.extrasound.it/" class="menu-link menu-shop" title="Torna al sito B2C extrasound.it"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3L5 8l5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>B2C</a>
    <a href="contatti.html" class="menu-cta"{cur(page, "contatti.html")}>Contattaci</a>
  </nav>
</header>'''

FOOTER = '''<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-col footer-brand">
      <a class="logo logo-sm" href="index.html" aria-label="Extrasound B2B, home">''' + LOGO + '''</a>
      <p>Progetto, fornitura e installazione di impianti hi-fi, multiroom e home cinema su misura, a cura di Extrasound.</p>
      <a class="btn btn-sm" href="richiesta.html">Richiedi preventivo</a>
    </div>
    <div class="footer-col">
      <p class="footer-head">Contatti</p>
      <p>Via Archimede, 605<br>47521 Cesena (FC) – Italia</p>
      <p>Tel. <a href="tel:+390547645626">+390547645626</a><br><a href="mailto:info@extrasound.it">info@extrasound.it</a></p>
    </div>
    <div class="footer-col">
      <p class="footer-head">Prodotti</p>
      <p><a href="elettroniche.html">Elettroniche</a><br><a href="elettroniche.html#linea=Z">· uscita a impedenza</a><br><a href="elettroniche.html#linea=V">· uscita a tensione costante 70/100 V</a><br><a href="diffusori.html">Diffusori</a><br><a href="diffusori.html#linea=Z">· a impedenza</a><br><a href="diffusori.html#linea=V">· a tensione costante 70/100 V</a><br><a href="sorgenti.html">Sorgenti</a><br><a href="caraudio.html">Car audio</a><br><a href="impianti.html">Impianti tipo</a></p>
      <p class="footer-head">Negozio online</p>
      <p><a href="https://www.extrasound.it/">Torna al sito B2C</a></p>
    </div>
  </div>
  <div class="footer-legal">
    <p><strong>EXTRASOUND Srl</strong> · Via Archimede, 605 · 47521 Cesena (FC) · Partita IVA IT04436860409 · CCIAA Forlì-Cesena REA FO411761 · Capitale sociale € 3.900,00 i.v.</p>
    <p><a href="https://www.extrasound.it/privacy-policy" target="_blank" rel="noopener">Privacy policy</a> · <a href="https://www.extrasound.it/utilizzo-dei-cookies" target="_blank" rel="noopener">Utilizzo dei cookies</a> · <a href="https://www.extrasound.it/condizioni-generali" target="_blank" rel="noopener">Condizioni generali</a></p>
  </div>
</footer>'''

def replace(html, name, content):
    pat = re.compile(rf'<!-- {name} -->.*?<!-- /{name} -->', re.S)
    assert pat.search(html), f"segnaposto {name} mancante"
    return pat.sub(lambda m: f'<!-- {name} -->\n{content}\n<!-- /{name} -->', html)

for p in PAGES:
    f = ROOT / p
    html = f.read_text(encoding="utf-8")
    html = replace(html, "HEADER", header(p))
    html = replace(html, "FOOTER", FOOTER)
    f.write_text(html, encoding="utf-8")
    print("ok", p)
