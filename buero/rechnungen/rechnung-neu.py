# Rechnung im aktuellen Design (weiß, roter Balken, seit R-0140).
# Aufruf: python3 rechnung-neu.py daten.json ausgabe.html logo.png
# Kunden- und Bankdaten stehen nur in daten.json (nie ins Repo legen).
import json, sys, base64, html
d = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]
LOGO = 'data:image/png;base64,' + base64.b64encode(open(sys.argv[3], 'rb').read()).decode()
e = html.escape
def eur(x): return f"{x:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
def menge(m): return f"{m:g}".replace('.', ',')
netto = round(sum(p['menge'] * p['preis'] for p in d['positionen']), 2)
ust = round(netto * 0.19, 2); brutto = round(netto + ust, 2)
rows = ''
for i, p in enumerate(d['positionen'], 1):
    rows += (f'<tr><td class="nr">{i:02d}</td><td><b>{e(p["titel"])}</b><div class="d">{e(p.get("text","")).replace(chr(10),"<br>")}</div></td>'
             f'<td class="n">{menge(p["menge"])} {e(p["einheit"])}</td><td class="n">{eur(p["preis"])}</td><td class="n b">{eur(p["menge"]*p["preis"])}</td></tr>')
meta = ''.join(f'<div><small>{k}</small>{e(v)}</div>' for k, v in d['meta'])
col = lambda t, l: f'<div><small>{t}</small>' + '<br>'.join(e(x) for x in l if not x.startswith('~')) + ''.join(f'<br><span class="g">{e(x[1:])}</span>' for x in l if x.startswith('~')) + '</div>'
b = d['bank']
doc = f'''<!doctype html><meta charset="utf-8"><style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font-family:Arial,"Liberation Sans",Helvetica,sans-serif;color:#1d1d1f;font-size:8.9pt}}
.page{{width:210mm;height:297mm;position:relative;padding:0 16mm 0;display:flex;flex-direction:column;overflow:hidden}}
.bar{{position:absolute;left:0;right:0;top:0;height:5mm;background:#c8161d}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;padding-top:8mm}}
.top img{{width:46mm}} .top .a{{text-align:right;color:#5c6066;line-height:1.6;font-size:8.8pt}}
h1{{font-size:17pt;margin:5mm 0 1mm}} .sub{{color:#5c6066;margin:0 0 5mm}}
small{{display:block;font-size:6.8pt;letter-spacing:.14em;text-transform:uppercase;color:#6b6f75;font-weight:700;margin-bottom:1.5mm}}
.meta{{display:grid;grid-template-columns:repeat(5,1fr);border-top:1px solid #d9d9d9;border-bottom:1px solid #d9d9d9;padding:3mm 0}}
.addr{{display:grid;grid-template-columns:1fr 1fr 1fr;margin:4mm 0 3mm;line-height:1.45}}
.g{{color:#8a8e94}} .intro{{color:#5c6066;margin:0 0 3mm}}
table{{width:100%;border-collapse:collapse}}
th{{font-size:6.8pt;letter-spacing:.14em;color:#6b6f75;text-align:left;padding:0 0 2mm;border-bottom:1.2px solid #1d1d1f}}
th.n,td.n{{text-align:right;white-space:nowrap;padding-left:3mm}}
td{{vertical-align:top;padding:0.8mm 0;border-bottom:1px solid #e6e6e6;line-height:1.28}}
td.nr{{color:#c8161d;font-weight:700;width:12mm}} .d{{color:#5c6066}} .b{{font-weight:700}}
tr{{page-break-inside:avoid}}
.sum{{margin:2mm 0 0 auto;width:85mm;line-height:1.7}} .sum div{{display:flex;justify-content:space-between}}
.sum .t{{border-top:1.2px solid #1d1d1f;margin-top:1.5mm;padding-top:1.5mm;font-size:13pt;font-weight:700}} .sum .t span:last-child{{color:#c8161d}}
.bank{{display:grid;grid-template-columns:1fr 1fr;background:#f3f4f6;border-left:3px solid #c8161d;border-radius:2mm;padding:4mm 6mm;margin-top:4mm;line-height:1.5;page-break-inside:avoid}}
.fr{{margin-top:4mm}}
.foot{{margin-top:auto;margin-bottom:7mm;display:flex;justify-content:space-between;color:#8a8e94;font-size:7.4pt;border-top:1px solid #e6e6e6;padding-top:3mm}}
</style><div class="page"><div class="bar"></div>
<div class="top"><img src="{LOGO}"><div class="a">Objektservice Aldermann<br>Bretzelbäckerstr. 3 · 52428 Jülich<br>0176 23751407<br>objektservicealdermann@gmail.com</div></div>
<h1>Rechnung</h1><p class="sub">Nr. {e(d["nummer"])} vom {e(d["datum"])}{(" · " + e(d["zusatz"])) if d.get("zusatz") else ""}</p>
<div class="meta">{meta}</div>
<div class="addr">{col("Rechnung an", d["an"])}{col("Ausführungsort", d["ort"])}{col("Von", ["Objektservice Aldermann","Inh. Jan-Luca Aldermann","Bretzelbäckerstr. 3, 52428 Jülich"])}</div>
<p class="intro">{e(d["einleitung"])}</p>
<table><tr><th></th><th>LEISTUNG</th><th class="n">MENGE</th><th class="n">PREIS (€)</th><th class="n">BETRAG (€)</th></tr>{rows}</table>
<div class="sum"><div><span>Nettobetrag</span><span>{eur(netto)} €</span></div><div><span>USt. 19 %</span><span>{eur(ust)} €</span></div><div class="t"><span>Gesamtbetrag</span><span>{eur(brutto)} €</span></div></div>
<div class="bank"><div><small>Bankverbindung</small>{e(b["empfaenger"])} · {e(b["bank"])}<br>IBAN {e(b["iban"])}<br>BIC {e(b["bic"])}</div><div><small>Verwendungszweck</small>{e(d["nummer"])}<br>Bitte bis {e(d["faellig"])} überweisen.</div></div>
<p class="fr">Bei Fragen zur Rechnung erreichen Sie uns unter 0176 23751407. Vielen Dank für die gute Zusammenarbeit.</p>
<div class="foot"><span>Objektservice Aldermann · Inhaber Jan-Luca Aldermann · Bretzelbäckerstr. 3 · 52428 Jülich · USt-IdNr. DE465887336</span><span>Seite 1 von 1</span></div>
</div>'''
open(out, 'w', encoding='utf-8').write(doc)
print(f"netto {eur(netto)} ust {eur(ust)} brutto {eur(brutto)}")
