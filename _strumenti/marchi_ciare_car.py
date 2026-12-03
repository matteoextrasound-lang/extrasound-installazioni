"""Schede CAR AUDIO: altoparlanti e subwoofer Ciare venduti da Extrasound (03/12/2026).

Dati: pagine prodotto di ciare.com, copiate in _dati/fonti/ciare_car.txt.
Entrano solo i modelli che Ciare assegna al mercato CAR o alla linea SPL (alta pressione sonora per auto).
Esclusi PTS440 e CT441: Ciare li mette nella linea PRO (vanno con i componenti professionali).
Note sui dati Ciare:
 - per alcuni woofer il sito riporta una "Frequency Range" con i due estremi uguali (es. 55 Hz - 55 Hz): non è usata;
 - per alcuni tweeter la risposta è scritta in "kHz" con valori in Hz (es. 4000kHz-20000kHz): si riporta 4 – 20 kHz;
 - "Depth" è la profondità totale, flangia compresa (verificato sui disegni quotati di CME200 e CME250).
Immagini: foto, curve e disegni pubblicati su extrasound.it. Le immagini "grafico" di CX171 e CX102 sono
segnaposto (logo), quindi non sono usate.
Eseguire dalla radice: python3 _strumenti/marchi_ciare_car.py"""
import json, re, sys
sys.path.insert(0, '_strumenti')
from schede_util import *

X = 'https://www.extrasound.it/'
CIARE = 'https://www.ciare.com/en/products/'
FONTE = DATI.parent / "fonti" / "ciare_car.txt"
TIPO_URL = {"LF": "lf-driver", "Tweeter": "tweeter", "Coaxial": "coaxial"}
SUB = {"CS130", "CS160"}
MAT = {"Aluminum": "alluminio", "Aluminium": "alluminio", "Steel": "acciaio", "Dopedcellulosefiber": "fibra di cellulosa trattata",
       "TreatedCellulose": "cellulosa trattata", "Cellulosefiber": "fibra di cellulosa", "Silk": "seta", "Silksoftdome": "cupola morbida in seta",
       "Mylar": "mylar", "Kapton": "kapton", "Neodymium": "neodimio", "Fast-On": "faston", "Faston": "faston"}
VERS_8 = {"HWG160": ("lf-driver/6.5/8/HWG160", "Versione da 8 Ω: sensibilità 91 dB, Qts 0,27, cassa reflex consigliata 15 dm³.")}


def num(s):
    """'165.5mm' -> '165,5 mm'"""
    if "+" in s:
        return " + ".join(num(x) for x in s.split("+"))
    m = re.match(r"([\d.]+)\s*(.*)", s)
    if not m:
        return s
    n, u = m.groups()
    n = n.replace(".", ",")
    return f"{n} {u}".strip()


def mm(s):
    return float(re.match(r"[\d.]+", s).group())


def leggi():
    out = []
    for r in FONTE.read_text(encoding="utf-8").splitlines():
        if not r or r.startswith("#"):
            continue
        pid, m, tipo, poll, merc, imp, imgs, slug, dati = r.split("|")
        d = dict(kv.split(":", 1) for kv in dati.split())
        out.append(dict(id=int(pid), m=m, tipo=tipo, poll=poll, merc=merc.split(), imp=imp, imgs=imgs.split(","), slug=slug, d=d))
    return out


def risposta(d):
    f = d.get("F")
    if not f:
        return None
    a, b = f.split("-")
    if a == b:
        return None
    def hz(x):
        v = float(re.match(r"[\d.]+", x).group())
        if x.endswith("kHz") and v >= 1000:
            v = v / 1000          # errore di unità sul sito Ciare (4000kHz = 4 kHz)
        elif x.endswith("kHz"):
            pass
        else:
            return f"{v:g} Hz" if v < 1000 else f"{v/1000:g} kHz".replace(".", ",")
        return f"{v:g} kHz".replace(".", ",")
    return f"{hz(a)} – {hz(b)}"


def carico(d):
    rl = d.get("RL")
    if rl == "Cardoorpanel":
        return "pannello della portiera"
    if rl == "VentedBox":
        return f"cassa reflex da {num(d['RE'])}" + (f", accordo {num(d['RT'])}" if d.get("RT") else "") if d.get("RE") else "cassa reflex"
    if rl == "Sealedbox":
        return f"cassa chiusa da {num(d['RE'])}" if d.get("RE") else "cassa chiusa"
    return None


def card(slug, voci):
    f = DATI / f"{slug}.json"
    if not f.exists():
        return None
    q = json.loads(f.read_text(encoding="utf-8"))
    return {"titolo": f"{q['brand']} {q['model']}", "link": f"scheda-{slug}.html", "img": q["img"]["src"], "alt": q["img"]["alt"], "voci": voci}


def scheda(p):
    m, d, t = p["m"], p["d"], p["tipo"]
    sub = m in SUB
    spl = "SPL" in p["merc"]
    kind = "sub" if sub else {"LF": "woofer", "Tweeter": "tweeter", "Coaxial": "coax"}[t]
    poll = p["poll"].replace(".", ",") + "″"
    linea = ("linea SPL (alta pressione sonora)" if p["merc"] == ["SPL"] else
             "linee Car e SPL" if spl else "linee Car e Home" if "HOME" in p["merc"] else "linea Car")
    Z = num(d["Z"]).replace(" + ", " + ")
    zt = "2 × 4 Ω (doppia bobina)" if sub else Z
    pot = f"{num(d['Pn'])} nominali · {num(d['Pc'])} continui"
    nome = {"sub": "subwoofer", "woofer": "woofer", "tweeter": "tweeter", "coax": "altoparlante coassiale"}[kind]
    tipo_label = {"sub": "Subwoofer per auto", "woofer": "Woofer per auto", "tweeter": "Tweeter per auto", "coax": "Coassiale per auto"}[kind]
    if spl and kind != "sub":
        tipo_label = tipo_label.replace(" per auto", " SPL per auto")
    car = carico(d)
    rsp = risposta(d)
    C, OD, H, T = d["C"], d["OD"], d["H"], d["T"]
    prof_m = f"{mm(H) - mm(T):g} mm".replace(".", ",")

    # immagini
    def U_(f):
        if f.startswith("~"):
            return f"ciare-{m.lower()}{f[1:]}-1000.jpg"
        return f
    imgs = [U_(f) for f in p["imgs"]]
    if m in ("CX171", "CX102"):
        imgs = [i for i in imgs if "grafico" not in i]
    viste = []
    for f in imgs[1:]:
        if "grafico" in f:
            viste.append((f, f"Curve di risposta e impedenza del Ciare {m}", "Risposta in frequenza (rosso) e impedenza (blu), grafico Ciare"))
        elif "risposta" in f:
            viste.append((f, f"Curva di risposta in frequenza del Ciare {m}", "Risposta in frequenza, grafico Ciare"))
        elif "impedenza" in f:
            viste.append((f, f"Curva di impedenza del Ciare {m}", "Impedenza, grafico Ciare"))
        elif "dimensioni" in f or f.endswith("-1.jpg"):
            viste.append((f, f"Disegno quotato del Ciare {m}", "Disegno quotato Ciare (mm)"))
        elif f.endswith("-2-1000.jpg"):
            viste.append((f, f"Ciare {m} con gli anelli di montaggio", "Tweeter e anelli di montaggio"))

    # colonne
    car_v = [f"Diametro nominale {num(d['D'])} ({poll}).", f"Impedenza {zt}.",
             f"Potenza nominale {num(d['Pn'])}, continua {num(d['Pc'])}.", f"Sensibilità {num(d['S'])}."]
    if rsp:
        car_v.append(f"Risposta {rsp}.")
    car_v.append(f"Bobina da {num(d['VC'])}.")
    mat = d.get("DM") or d.get("CM")
    if mat:
        car_v.append(("Cupola" if kind == "tweeter" else "Cono") + f" in {MAT.get(mat, mat)}." if "cupola" not in MAT.get(mat, "") else f"{MAT[mat].capitalize()}.")
    if d.get("MM"):
        car_v.append(f"Magnete in {MAT.get(d['MM'], d['MM'])}.")
    if d.get("B"):
        car_v.append(f"Cestello in {MAT.get(d['B'], d['B'])}.")
    par = [f"Fs {num(d['Fs'])}."]
    for k, lab in (("Qts", "Qts"), ("Vas", "Vas"), ("Xm", "Xmax"), ("Sd", "Sd")):
        if d.get(k):
            par.append(f"{lab} {num(d[k])}.")
    if d.get("RX"):
        par.append(f"Crossover consigliato da Ciare: {num(d['RX'])}.")
    if car:
        par.append(f"Carico consigliato da Ciare: {car}.")
    if m in VERS_8:
        par.append(VERS_8[m][1])
    mon = [f"Diametro esterno {num(OD)}.", f"Foro sul pannello Ø {num(C)}.", f"Profondità totale {num(H)}, flangia e guarnizione {num(T)}.",
           f"Peso {num(d['W'])}."]
    if d.get("CT"):
        mon.append(f"Terminali {MAT.get(d['CT'], d['CT'])}.")

    # testi
    intro = [f"Il <strong>Ciare {m}</strong> è un {nome} da {poll} a {zt} {'delle' if linea.startswith('linee') else 'della'} {linea} di Ciare: {pot}, sensibilità {num(d['S'])}."]
    if kind == "tweeter":
        intro.append(f"Riproduce gli alti{(' (' + rsp + ')') if rsp else ''}: si usa con un woofer o un midwoofer, con il filtro passa-alto del DSP o un crossover passivo.")
    elif kind == "coax":
        intro.append("Woofer e tweeter nello stesso altoparlante: sostituisce gli altoparlanti originali con un solo foro, senza tweeter separato.")
    elif m in VERS_8:
        intro.append(f"Disponibile in versione da 4 Ω o da 8 Ω. Ciare indica una {car}.")
    elif kind == "sub":
        intro.append(f"Doppia bobina da 4 Ω: in serie dà 8 Ω, in parallelo 2 Ω. Ciare indica una {car}.")
    else:
        intro.append(f"Ciare indica {('il montaggio nel ' + car) if car == 'pannello della portiera' else ('una ' + car) if car else 'il carico nella documentazione'}"
                     + ("; con alta sensibilità per impianti ad alta pressione sonora." if spl else "."))

    chiave = [f"{tipo_label.split(' per')[0]} {poll} · {zt.split(' (')[0]}", pot.replace(" · ", " · "), f"Foro Ø {num(C)} · profondità {num(H)}"]
    righe = [tipo_label, linea[0].upper() + linea[1:], f"Ø {num(OD)} · foro {num(C)}"]

    # cosa si collega
    dsp406 = card("goldhorn-dspa-406-v2", ["Un canale amplificato per ogni altoparlante.", "Filtri, ritardi ed equalizzazione dal software Goldhorn."])
    dsp206 = card("goldhorn-dspa-206", ["Si collega alla radio originale: 4 canali per anteriori e posteriori.", "Uscite RCA per un subwoofer."])
    dsp1216 = card("goldhorn-dspa-1216-plus", ["Canali da 80 W e da 150 W / 4 Ω max, anche a ponte.", "Filtri e ritardi per ogni canale."])
    tw = {"titolo": "Tweeter", "icona": "diffusore", "link": "caraudio.html#cat=T",
          "voci": ["Con un woofer serve un tweeter per gli alti, su un canale separato del DSP o con un crossover passivo.", "Tweeter Ciare per auto in questa sezione."]}
    wf = {"titolo": "Woofer e midwoofer", "icona": "diffusore", "link": "caraudio.html#cat=K",
          "voci": ["Il tweeter lavora insieme a un woofer o midwoofer che copre medi e bassi.", "Woofer Ciare per auto in questa sezione."]}
    sb = {"titolo": "Subwoofer", "icona": "subwoofer", "link": "caraudio.html#linea=B",
          "voci": ["Per i bassi più profondi: canale del DSP o amplificatore dedicato."]}
    if kind == "woofer":
        coll = [dsp1216 if spl else dsp406, tw]
    elif kind == "tweeter":
        coll = [dsp1216 if spl else dsp406, wf]
    elif kind == "coax":
        coll = [dsp206, sb]
    else:
        coll = [dsp1216, {"titolo": "Collegamento delle bobine", "icona": "cavo",
                          "voci": ["Serie: 8 Ω. Parallelo: 2 Ω, solo con amplificatori che accettano 2 Ω.", "Le due bobine sempre collegate, con la stessa polarità."]}]
    if "HOME" in p["merc"]:
        coll.append({"titolo": "Anche per casa", "icona": "diffusore", "voci": ["Ciare lo inserisce anche nella linea Home, per diffusori da casa."]})
    coll = [c for c in coll if c]

    # sistemi
    if kind == "coax":
        zone = [{"label": f"Anteriori · 2 × {m}"}, {"label": f"Posteriori · 2 × {m}"}, {"label": "Subwoofer · uscita RCA", "tipo": "sub"}]
        schema = {"titolo": "Coassiali sulla radio originale", "apparecchio": "DSP amplificato",
                  "voci": ["Il DSP prende il segnale dalla radio e pilota i quattro coassiali, un canale ciascuno.", "Subwoofer facoltativo sull'uscita RCA."], "zone": zone}
    elif kind == "sub":
        schema = {"titolo": "Impianto con subwoofer", "apparecchio": "DSP amplificato",
                  "voci": ["Anteriori e posteriori sui canali del DSP; il subwoofer su un canale dedicato con filtro passa-basso.", f"Bobine in serie (8 Ω) o in parallelo (2 Ω) secondo l'amplificatore."],
                  "zone": [{"label": "Anteriori"}, {"label": "Posteriori"}, {"label": f"Subwoofer {m} · in cassa", "tipo": "sub"}]}
    else:
        io_w = f"{m} · " if kind == "woofer" else ""
        io_t = f"{m} · " if kind == "tweeter" else ""
        schema = {"titolo": "Anteriore a due vie con DSP", "apparecchio": "DSP amplificato",
                  "voci": ["Tweeter e woofer su canali separati: il DSP divide le frequenze e allinea i tempi.", "Subwoofer facoltativo su un canale o sull'uscita RCA."],
                  "zone": [{"label": f"Tweeter {io_t}sx e dx", "tipo": "2"}, {"label": f"Woofer {io_w}sx e dx", "tipo": "2"}, {"label": "Subwoofer · uscita RCA", "tipo": "sub"}]}
    dove = {"titolo": "Dove montarlo", "voci": []}
    if kind == "tweeter":
        dove["voci"] = ["Nel montante del parabrezza, nel triangolo dello specchietto o in alto sulla portiera, rivolto verso chi ascolta.",
                        f"Dietro il supporto servono {num(H)} di profondità (flangia compresa)."]
    elif kind == "sub":
        dove["voci"] = [f"In una cassa: Ciare indica una {car}.", "Nel bagagliaio o sotto un sedile, in base al volume disponibile."]
    else:
        dove["voci"] = [("Nella portiera, al posto dell'altoparlante originale" if kind == "coax" or car == "pannello della portiera" else
                         f"In portiera, al posto dell'altoparlante originale, oppure in una cassa: per la cassa Ciare indica una {car}") + ".",
                        f"Foro Ø {num(C)}; dietro il pannello servono {prof_m} (profondità totale {num(H)} meno flangia {num(T)}): controlla il finestrino abbassato."]
    taglio = {"tweeter": f"Filtro passa-alto dal DSP{(' (Ciare consiglia ' + num(d['RX']) + ')') if d.get('RX') else (' sopra l’inizio della risposta, ' + rsp.split(' – ')[0]) if rsp else ''}; mai senza filtro.",
              "woofer": "Filtro passa-alto per proteggerlo dai bassi più profondi se c'è un subwoofer, passa-basso verso il tweeter.",
              "coax": "Passa-alto dal DSP per alleggerire i bassi se c'è un subwoofer; livelli bilanciati tra anteriori e posteriori.",
              "sub": "Filtro passa-basso dal DSP e livello rispetto agli altoparlanti; fase o ritardo per allinearlo agli anteriori."}[kind]
    passi = [["Foro", f"Foro Ø {num(C)} sul pannello o su un anello adattatore; diametro esterno {num(OD)}."],
             ["Profondità", f"Profondità totale {num(H)}: verifica lo spazio dietro il pannello prima di tagliare."],
             ["Cavi", "Cavo dal canale del DSP all'altoparlante; nella portiera passa dal soffietto in gomma tra scocca e porta."],
             ["Polarità", "+ sul terminale positivo, − sul negativo, uguale su tutti gli altoparlanti dell'impianto."
              + (" Le due bobine con la stessa polarità." if kind == "sub" else "")],
             ["Fissaggio", "Viti sul pannello con la guarnizione: il pannello non deve vibrare e non devono esserci fughe d'aria intorno." if kind != "tweeter"
              else "Nel supporto o con gli anelli di montaggio, orientato verso chi ascolta."],
             ["Taratura", taglio]]
    mont = {"titolo": "Montaggio in 6 passi", "passi": passi}
    if kind == "sub":
        mont["tabella"] = [["Bobine", "Impedenza"], ["In serie", "8 Ω"], ["In parallelo", "2 Ω"]]

    fonti = [{"label": f"pagina Ciare {m}", "url": f"{CIARE}{TIPO_URL[t]}/{p['poll']}/{p['imp']}/{m}"}]
    if m in VERS_8:
        fonti.append({"label": f"pagina Ciare {m} 8 Ω", "url": CIARE + VERS_8[m][0]})

    cat = {"sub": "Y", "woofer": "K", "tweeter": "T", "coax": "C"}[kind] + ("G" if spl else "")
    out = {"id": p["id"], "slug": f"ciare-{m.lower()}", "brand": "Ciare", "model": m, "tipo": "caraudio", "gruppo": "B" if kind == "sub" else "A",
           "componente": True, "cat": cat, "crop": True, "tab": "Car<br>audio", "tipo_label": tipo_label, "lato_titolo": "Misure di montaggio",
           "meta": f"Ciare {m}: {nome} per auto da {poll}, {zt}, {pot}. Foro Ø {num(C)}, profondità {num(H)}. Dati Ciare, schemi e montaggio per l'installatore.",
           "chiave": chiave, "righe": righe, "intro": intro,
           "img": {"src": U + imgs[0], "alt": f"Ciare {m}, {nome} per auto da {poll}"},
           "colonne": [{"titolo": "Caratteristiche", "voci": car_v}, {"titolo": "Parametri", "voci": par}, {"titolo": "Montaggio", "voci": mon}],
           "misure": {"forma": "tondo", "foro": num(C), "est": num(OD), "prof": prof_m, "prof_tot": f"totale {num(H)}",
                      "nota": f"Dati Ciare: foro Ø {num(C)}, diametro esterno {num(OD)}, profondità totale {num(H)} con flangia e guarnizione da {num(T)}. Disegno non in scala."},
           "collega": coll, "sistemi": [schema, dove, mont],
           "viste": [{"src": U + f, "alt": a, "caption": c} for f, a, c in viste],
           "extrasound": X + f"ciare-{m.lower()}-" + p["slug"][1:], "fonti": fonti}
    return salva(out)


if __name__ == "__main__":
    for p in leggi():
        print(scheda(p))
