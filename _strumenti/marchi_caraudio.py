"""Schede CAR AUDIO: le 19 elettroniche Goldhorn vendute da Extrasound (03/12/2026).
Dati dalle pagine prodotto del produttore (goldhornaudio.com) e dai suoi PDF (manuali P5 DSP Ultra e P3 Plus,
introduzioni al software DSPA). Il sito goldhornaudio.eu (importatore LEUPEN) NON è usato: in più punti
contraddice il produttore (potenze, canali, ingressi).
Disegni quotati e schemi d'impianto: immagini Goldhorn pubblicate sulle pagine di extrasound.it.
Quello che il produttore non dichiara (fusibile, sezione dei cavi, assorbimento) resta "da confermare".
Eseguire due volte dalla radice (la seconda risolve le schede collegate): python3 _strumenti/marchi_caraudio.py"""
import json, sys
sys.path.insert(0, '_strumenti')
from schede_util import *

X = 'https://www.extrasound.it/'
GH = 'https://www.goldhornaudio.com/product/'
def F(l, u): return {"label": l, "url": u}
MAN_P5 = F("manuale Goldhorn P5 DSP Ultra", "https://www.goldhornaudio.com/zb_users/upload/2024/07/202407051720233942365615.pdf")
MAN_P3 = F("manuale Goldhorn P3 Plus", "https://www.goldhornaudio.com/zb_users/upload/2024/07/202407051720234600748570.pdf")
SW = "https://www.goldhornaudio.com/zb_users/upload/2024/11/"
TUNING = {"206": SW + "202411201732170605881303.pdf", "406": SW + "202411201732170617498424.pdf",
          "816": SW + "202411201732170673712915.pdf", "1216": SW + "202411201732170735398405.pdf",
          "2416": SW + "202411201732170772685748.pdf"}
DOWNLOAD = F("download Goldhorn (software e manuali)", "https://www.goldhornaudio.com/download.html")

RADIO = {"titolo": "Autoradio originale", "icona": "sorgente",
         "voci": ["Ingressi alto livello: si collegano ai cavi degli altoparlanti originali, senza cambiare la radio.",
                  "In alternativa ingressi RCA o digitali da una sorgente dedicata."]}
ALTOP = {"titolo": "Altoparlanti", "icona": "diffusore", "link": "caraudio.html#linea=A",
         "voci": ["Uscite amplificate verso tweeter, midrange, woofer e subwoofer: ogni via su un canale separato.",
                  "Filtri, ritardi ed equalizzazione per ogni canale dal software Goldhorn.", "Altoparlanti e subwoofer Ciare per auto in questa sezione."]}
PC = {"titolo": "Taratura", "icona": "app",
      "voci": ["Software Goldhorn DSP per PC Windows (scaricabile dal sito Goldhorn).", "Per una taratura precisa si usa un microfono di misura."]}


def passi(ingresso, uscita, extra=None):
    p = [["Alimentazione", "B+ al polo positivo della batteria con fusibile vicino alla batteria (valore nel manuale del prodotto, da confermare); GND al telaio su un punto pulito e vicino."],
         ["Accensione", "ACC al segnale di accensione della radio (remote); su alcuni modelli l'accensione può avvenire dal segnale sugli ingressi alto livello."],
         ["Ingressi", ingresso],
         ["Uscite", uscita],
         ["Amplificatori esterni", "Il terminale di comando amplificatori accende gli amplificatori collegati alle uscite RCA."],
         ["Taratura", "Crossover, ritardi, fase ed equalizzazione da software Goldhorn, poi verifica d'ascolto in auto."]]
    for e in ([extra] if extra and isinstance(extra[0], str) else extra or []):
        i = next((k for k, x in enumerate(p) if x[0] == e[0]), 4)
        p[i] = e
    return p


def card(slug, voci):
    f = DATI / f"{slug}.json"
    if not f.exists():
        return None
    d = json.loads(f.read_text(encoding="utf-8"))
    return {"titolo": f"{d['brand']} {d['model']}", "link": f"scheda-{slug}.html", "img": d["img"]["src"], "alt": d["img"]["alt"], "voci": voci}


def coll(*voci):
    return [v for v in voci if v]


def base(d, imgs, gui, retro, viste=(), retro_cap="", gui_cap=""):
    d |= {"brand": "Goldhorn", "tipo": "caraudio", "gruppo": "E", "crop": True, "tab": "Car<br>audio", "lato_titolo": "Cosa si collega",
          "img": {"src": U + imgs[0], "alt": imgs[1]},
          "gui": {"src": U + gui[0], "alt": gui[1], "caption": gui_cap},
          "retro": {"src": U + retro[0], "alt": retro[1], "titolo": "Connessioni", "caption": retro_cap}}
    if viste:
        d["viste"] = [{"src": U + v[0], "alt": v[1], "caption": v[2]} for v in viste]
    return salva(d)


def sist_proc(nome, quali="Uscite RCA verso gli amplificatori: una coppia di canali per ogni via."):
    return {"titolo": "Impianto multivia con amplificatori esterni", "apparecchio": nome,
            "voci": ["Il segnale della radio originale entra dagli ingressi alto livello, il processore divide le vie.", quali],
            "zone": [{"label": "Anteriori · tweeter e midwoofer"}, {"label": "Posteriori"}, {"label": "Subwoofer", "tipo": "sub"}]}


def sist_ampli(nome, canali):
    return {"titolo": "Impianto su radio originale", "apparecchio": nome,
            "voci": ["Ingressi alto livello dai cavi degli altoparlanti originali.", canali],
            "zone": [{"label": "Anteriori · tweeter e midwoofer"}, {"label": "Posteriori"}, {"label": "Subwoofer", "tipo": "sub"}]}


def main():
    out = []
    v4 = card("goldhorn-virtuoso-v4-145ab", ["Ingressi RCA con regolazione del guadagno per ogni canale.", "4 × 145 W / 4 Ω a 14,4 V."])
    v6 = card("goldhorn-virtuoso-v6-130ab", ["Ingressi RCA con regolazione del guadagno per ogni canale.", "6 × 130 W / 4 Ω a 14,4 V."])
    d1216 = card("goldhorn-dspa-1216-plus", ["Ingressi digitali ottico e coassiale.", "8 × 80 W + 4 × 150 W / 4 Ω max."])
    d816 = card("goldhorn-dspa-816-pro", ["Ingressi ottico e coassiale fino a 192 kHz / 24 bit.", "8 × 80 W / 4 Ω max."])
    dsp16 = card("goldhorn-dsp16-ultra", ["16 ingressi alto livello e 16 uscite RCA.", "Taratura da software Goldhorn."])
    dsp10 = card("goldhorn-dsp-10", ["8 ingressi alto livello e 10 uscite RCA.", "Bluetooth 5.0 aptX HD."])

    # ================= LETTORI HI-RES (R) =================
    out.append(base({"id": 38963, "slug": "goldhorn-p1", "model": "P1", "cat": "R", "tipo_label": "Lettore Hi-Res car audio",
        "meta": "Goldhorn P1: lettore Hi-Res per auto con DAC AKM AK4490, ingressi alto livello e uscite digitali. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore Hi-Res · DAC AKM AK4490", "4 ingressi alto livello · 2 AUX", "Uscite ottica e coassiale"],
        "righe": ["Lettore Hi-Res", "Sorgente per un processore", "180 × 140,5 × 36 mm"],
        "intro": ["Il <strong>Goldhorn P1</strong> è un lettore di musica ad alta risoluzione per l'auto: legge i file e passa il segnale in digitale, dall'uscita ottica o coassiale, a un processore DSP.",
                  "Ha 4 ingressi alto livello per la radio originale, 2 ingressi AUX e il Bluetooth 5.0 aptX."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["DAC AKM AK4490 (32 bit / 768 kHz PCM).", "Operazionale Texas Instruments OPA2604.", "Bluetooth 5.0 aptX.", "Misure dal disegno Goldhorn: 180 × 140,5 × 36 mm."]},
                    {"titolo": "Ingressi", "voci": ["4 ingressi alto livello.", "2 ingressi AUX.", "Bluetooth 5.0."]},
                    {"titolo": "Uscite", "voci": ["1 uscita ottica.", "1 uscita coassiale."]}],
        "collega": coll(RADIO, d1216, d816),
        "sistemi": [{"titolo": "Sorgente digitale per un processore", "apparecchio": "Processore DSP",
                     "voci": ["Uscita ottica o coassiale del P1 verso l'ingresso digitale del processore o del DSP amplificato.", "Il processore divide le vie e pilota gli altoparlanti."],
                     "zone": [{"label": "Anteriori · tweeter e midwoofer"}, {"label": "Posteriori"}, {"label": "Subwoofer", "tipo": "sub"}]},
                    {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sugli ingressi alto livello, oppure sorgente sugli ingressi AUX.", "Uscita ottica o coassiale verso il processore DSP.")}],
        "extrasound": X + "goldhorn-p1-lettore-digitale-hi-res-per-car-audio-con-bluetooth-5-0",
        "fonti": [F("pagina Goldhorn P1", GH + "dsd-player-only/p1.html"), DOWNLOAD]},
        ("Goldhorn-P1.jpg", "Goldhorn P1 color oro rosa visto di tre quarti"), ("Goldhorn-P1-fronte-retro.jpg", "Goldhorn P1, i due pannelli: uscite e porte USB"),
        ("Goldhorn-P1-fronte-retro.jpg", "Goldhorn P1, i due pannelli con le connessioni"),
        [("Goldhorn-P1-dimensioni.jpg", "Disegno quotato del Goldhorn P1", "Disegno quotato"),
         ("Goldhorn-P1-esempio-1.jpg", "Schema del Goldhorn P1 con autoradio originale, altoparlanti e subwoofer passivo", "Schema Goldhorn: autoradio originale e subwoofer passivo"),
         ("Goldhorn-P1-esempio-2.jpg", "Schema del Goldhorn P1 in digitale verso un processore esterno", "Schema Goldhorn: uscita digitale verso un processore")],
        "Ingressi alto livello e AUX, uscite ottica e coassiale, porte USB.", "Controllo dal pannello, dal telecomando o dall'app Goldhorn."))

    out.append(base({"id": 39920, "slug": "goldhorn-p2-pro", "model": "P2 PRO", "cat": "R", "tipo_label": "Lettore Hi-Res car audio",
        "meta": "Goldhorn P2 PRO: lettore DSD256 per auto con doppio DAC AKM AK4493, 6 uscite RCA e uscite digitali. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore DSD256 · 2 DAC AKM AK4493", "4 ingressi alto livello · 2 AUX", "6 RCA · ottica · coassiale"],
        "righe": ["Lettore Hi-Res", "Sorgente per un processore", "194 × 145,6 × 40,5 mm"],
        "intro": ["Il <strong>Goldhorn P2 PRO</strong> è un lettore Hi-Res per l'auto con decodifica DSD256 in hardware e due DAC AKM AK4493.",
                  "Passa il segnale a un processore dall'uscita ottica o coassiale fino a 192 kHz / 24 bit, oppure dalle 6 uscite RCA."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["Decodifica DSD256 in hardware.", "2 DAC AKM AK4493 (32 bit / 768 kHz PCM).", "Operazionale Texas Instruments OPA2604.", "Misure dal disegno Goldhorn: 194 × 145,6 × 40,5 mm."]},
                    {"titolo": "Ingressi", "voci": ["4 ingressi alto livello.", "2 ingressi AUX."]},
                    {"titolo": "Uscite", "voci": ["6 uscite RCA.", "1 uscita ottica.", "1 uscita coassiale fino a 192 kHz / 24 bit."]}],
        "collega": coll(RADIO, d1216, d816),
        "sistemi": [{"titolo": "Sorgente per un impianto multivia", "apparecchio": "Processore DSP",
                     "voci": ["Uscita ottica o coassiale verso il processore, che divide le vie e pilota gli amplificatori.", "Schema Goldhorn nelle immagini qui sotto."],
                     "zone": [{"label": "Anteriori · tweeter e midwoofer"}, {"label": "Posteriori"}, {"label": "Subwoofer", "tipo": "sub"}]},
                    {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sugli ingressi alto livello, oppure sorgente sugli ingressi AUX.", "Ottica o coassiale verso il processore; in alternativa le 6 uscite RCA.")}],
        "extrasound": X + "goldhorn-p2-pro-dsd-player-transport-hi-fi-con-uscite-digitali-e-controllo-da-app",
        "fonti": [F("pagina Goldhorn P2 PRO", GH + "dsd-player-only/p2pro.html"), DOWNLOAD]},
        ("Goldhorn-P2-PRO.jpg", "Goldhorn P2 PRO nero, lato uscite RCA e lato porte USB"), ("Goldhorn-P2-PRO.jpg", "Goldhorn P2 PRO nero visto dai due lati"),
        ("Goldhorn-P2-PRO.jpg", "Goldhorn P2 PRO, pannelli con uscite RCA e porte"),
        [("Goldhorn-P2-PRO-dimensioni.jpg", "Disegno quotato del Goldhorn P2 PRO", "Disegno quotato"),
         ("Goldhorn-P2-PRO-schema.jpg", "Schema del Goldhorn P2 PRO con processore esterno e impianto multivia", "Schema Goldhorn: processore esterno e impianto multivia")],
        "Ingressi alto livello e AUX, 6 uscite RCA, uscite ottica e coassiale, porte USB.", "Controllo dal pannello, dal telecomando o dall'app Goldhorn."))

    out.append(base({"id": 40582, "slug": "goldhorn-p3-plus", "model": "P3 PLUS", "cat": "R", "tipo_label": "Lettore Hi-Res car audio",
        "meta": "Goldhorn P3 PLUS: lettore DSD256 per auto con DAC ESS ES9028Pro, alimentazione 11–16 V, uscite RCA e digitali. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore DSD256 · DAC ESS ES9028Pro", "4 ingressi alto livello · 11–16 V", "2 RCA · ottica · coassiale"],
        "righe": ["Lettore Hi-Res", "Sorgente per un processore", "217 × 170 × 43 mm"],
        "intro": ["Il <strong>Goldhorn P3 PLUS</strong> è un lettore Hi-Res per l'auto con DAC ESS ES9028Pro e decodifica DSD256 in hardware.",
                  "Alimentazione 11–16 V con accensione dal segnale ACC della radio; uscite RCA, ottica e coassiale verso il processore."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["DAC ESS ES9028Pro (32 bit / 768 kHz PCM), clock a femtosecondi.", "Operazionale Texas Instruments OPA1612.", "Decodifica DSD256 in hardware.", "Alimentazione 11–16 V; accensione ACC.", "217 × 170 × 43 mm."]},
                    {"titolo": "Ingressi", "voci": ["4 ingressi alto livello (SL, SR, FL, FR), 10 Vrms massimi."]},
                    {"titolo": "Uscite", "voci": ["2 uscite RCA, 11,2 Vp-p (4 Vrms).", "1 uscita ottica e 1 coassiale fino a 192 kHz / 24 bit.", "1 uscita video CVBS (NTSC).", "Terminale AMP per comandare gli amplificatori esterni."]}],
        "collega": coll(RADIO, d1216, d816),
        "sistemi": [{"titolo": "Sorgente per un impianto multivia", "apparecchio": "Processore DSP",
                     "voci": ["Autoradio originale sugli ingressi alto livello; uscita digitale verso il processore.", "Schema Goldhorn nelle immagini qui sotto."],
                     "zone": [{"label": "Anteriori · tweeter e midwoofer"}, {"label": "Posteriori"}, {"label": "Subwoofer", "tipo": "sub"}]},
                    {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sugli ingressi alto livello SL, SR, FL, FR.", "Ottica o coassiale verso il processore; RCA L/R in alternativa.")}],
        "extrasound": X + "goldhorn-p3-plus-player-digitale-hi-res-per-car-audio",
        "fonti": [F("pagina Goldhorn P3 Plus", GH + "dsd-player-only/p3plus.html"), MAN_P3]},
        ("Goldhorn-P3-PLUS.jpg", "Goldhorn P3 PLUS nero, lato uscite RCA e lato porte USB"), ("Goldhorn-P3-PLUS.jpg", "Goldhorn P3 PLUS nero visto dai due lati"),
        ("Goldhorn-P3-PLUS.jpg", "Goldhorn P3 PLUS, pannelli con uscite e porte"),
        [("Goldhorn-P3-PLUS-dimensioni.jpg", "Disegno quotato del Goldhorn P3 PLUS", "Disegno quotato: 217 × 170 × 43 mm"),
         ("Goldhorn-P3-PLUS-schema.jpg", "Schema del Goldhorn P3 PLUS con autoradio originale, processore esterno e impianto multivia", "Schema Goldhorn: autoradio originale, processore e impianto multivia")],
        "B+, GND, ACC e AMP; ingressi alto livello SL/SR/FL/FR; uscite RCA, ottica, coassiale e video.", "Tasto RST per il reset; LED PWR blu quando il lettore è pronto."))

    # ================= LETTORI CON DSP (Q) =================
    out.append(base({"id": 45144, "slug": "goldhorn-p1-dsp", "model": "P1 DSP", "cat": "Q", "tipo_label": "Lettore Hi-Res con DSP",
        "meta": "Goldhorn P1 DSP: lettore Hi-Res con DSP per auto, 4 ingressi alto livello, 8 uscite RCA e Bluetooth 5.0. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore Hi-Res con DSP", "4 ingressi alto livello · USB-OTG", "8 uscite RCA · Bluetooth 5.0"],
        "righe": ["Lettore con DSP", "Processore per 4 amplificatori stereo", "8 uscite RCA"],
        "intro": ["Il <strong>Goldhorn P1 DSP</strong> unisce lettore Hi-Res e processore DSP: prende il segnale della radio originale dagli ingressi alto livello e lo divide sulle 8 uscite RCA verso gli amplificatori.",
                  "Bluetooth 5.0 aptX HD, ingresso USB-OTG per lo smartphone; surround SKYATOM e loudness dinamica."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["Processore DSP con taratura da software Goldhorn.", "Surround SKYATOM e loudness dinamica.", "Bluetooth 5.0: aptX HD, aptX, AAC, SBC.", "Controllo da pannello, telecomando e comandi al volante (immagine Goldhorn)."]},
                    {"titolo": "Ingressi", "voci": ["4 ingressi alto livello.", "1 ingresso USB-OTG.", "1 ingresso ottico (dalla descrizione Goldhorn)."]},
                    {"titolo": "Uscite", "voci": ["8 uscite RCA."]}],
        "collega": coll(RADIO, v4, v6, PC),
        "sistemi": [sist_proc("P1 DSP"), {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sui 4 ingressi alto livello; smartphone su USB-OTG o Bluetooth.", "8 uscite RCA verso gli amplificatori: una coppia per via.")}],
        "extrasound": X + "goldhorn-p1-dsp-player-hi-res-dsd-con-dsp-8-canali",
        "fonti": [F("pagina Goldhorn P1 DSP", GH + "dsd-with-dsp/p1dsp.html"), DOWNLOAD]},
        ("Goldhorn-P1-DSP.jpg", "Goldhorn P1 DSP nero, lato uscite RCA e lato porte USB"), ("Goldhorn-P1-DSP-controller.jpg", "Telecomando, comandi al volante e pannello con display per il Goldhorn P1 DSP"),
        ("Goldhorn-P1-DSP.jpg", "Goldhorn P1 DSP, pannelli con uscite RCA e porte"), [],
        "Ingressi alto livello, USB, uscite RCA.", "Comandi previsti da Goldhorn: telecomando, comandi al volante, pannello con display."))

    out.append(base({"id": 38971, "slug": "goldhorn-p2-dsp-pro-v2", "model": "P2 DSP PRO V2.0", "cat": "Q", "tipo_label": "Lettore Hi-Res con DSP",
        "meta": "Goldhorn P2 DSP PRO V2.0: lettore Hi-Res con DSP a 31 bande, 6 DAC ESS, 8 ingressi alto livello e 12 uscite RCA. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore con DSP · 6 DAC ESS ES9038Q2M", "8 ingressi alto livello · 2 AUX · ottico", "12 uscite RCA · EQ 31 bande"],
        "righe": ["Lettore con DSP", "Processore per impianti multivia", "241 × 180 × 50 mm"],
        "intro": ["Il <strong>Goldhorn P2 DSP PRO V2.0</strong> è lettore Hi-Res e processore DSP: 8 ingressi alto livello per la radio originale e 12 uscite RCA verso gli amplificatori.",
                  "DSP con equalizzatore a 31 bande e rotazione di fase da 0° a 360° a passi di 1°; ingresso ottico fino a 192 kHz / 24 bit."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["6 DAC ESS ES9038Q2M (32 bit / 768 kHz PCM).", "DSP con equalizzatore a 31 bande.", "Fase regolabile da 0° a 360° (passo 1°).", "Chip Goldhorn GHA1000.", "Misure dal disegno Goldhorn: 241 × 180 × 50 mm."]},
                    {"titolo": "Ingressi", "voci": ["8 ingressi alto livello.", "2 ingressi AUX.", "1 ingresso ottico fino a 192 kHz / 24 bit."]},
                    {"titolo": "Uscite", "voci": ["12 uscite RCA."]}],
        "collega": coll(RADIO, v6, v4, PC),
        "sistemi": [sist_proc("P2 DSP PRO", "12 uscite RCA: fino a 6 coppie di canali verso gli amplificatori."), {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sugli 8 ingressi alto livello; sorgente digitale sull'ottico.", "12 uscite RCA verso gli amplificatori, una coppia per via.")}],
        "extrasound": X + "goldhorn-p2-dsp-pro-v2-player-dsp-hi-res-a-12-canali-con-6-dac-ess-e-taratura-31-bande",
        "fonti": [F("pagina Goldhorn P2 DSP PRO V2.0", GH + "dsd-with-dsp/p2dsppro.html"), DOWNLOAD]},
        ("Goldhorn-P2-DSP-PRO.jpg", "Goldhorn P2 DSP PRO color oro rosa, lato uscite RCA e lato porte USB"), ("Goldhorn-P2-DSP-PRO.jpg", "Goldhorn P2 DSP PRO visto dai due lati"),
        ("Goldhorn-P2-DSP-PRO.jpg", "Goldhorn P2 DSP PRO, pannelli con uscite RCA e porte"),
        [("Goldhorn-P2-DSP-PRO-dimensioni.jpg", "Disegno quotato del Goldhorn P2 DSP PRO", "Disegno quotato: 241 × 180 × 50 mm"),
         ("Goldhorn-P2-DSP-PRO-schema.jpg", "Schema del Goldhorn P2 DSP PRO V2.0 con autoradio originale e impianto multivia con amplificatori", "Schema Goldhorn: autoradio originale e impianto multivia")],
        "Ingressi alto livello e AUX, ottico, 12 uscite RCA, porte USB.", "Controllo da pannello, telecomando e app Goldhorn."))

    out.append(base({"id": 40008, "slug": "goldhorn-p5-dsp-ultra", "model": "P5 DSP Ultra", "cat": "Q", "tipo_label": "Lettore Hi-Res con DSP",
        "meta": "Goldhorn P5 DSP Ultra: lettore Hi-Res e DSP a 16 canali, 16 ingressi alto livello, 16 uscite RCA, 11–16 V. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore con DSP · 2 DAC ES9038Pro", "16 ingressi alto livello · 2 AUX", "16 uscite RCA · 11–16 V"],
        "righe": ["Lettore con DSP", "Processore per impianti multivia", "303 × 231 × 50 mm"],
        "intro": ["Il <strong>Goldhorn P5 DSP Ultra</strong> è il lettore con DSP di punta Goldhorn: 16 ingressi alto livello per sistemi originali multicanale e 16 uscite RCA verso gli amplificatori.",
                  "DSP ADI a tre core a 295 MHz, due DAC ES9038Pro, ritardi a passi di 0,005 ms; alimentazione 11–16 V."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["DSP ADI a 3 core, 295 MHz; campionamento interno fino a 192 kHz.", "2 DAC ES9038Pro (32 bit / 768 kHz PCM); clock a femtosecondi.", "Ritardo regolabile a passi di 0,005 ms.", "Chip Goldhorn GHA2000.", "Alimentazione 11–16 V; 303 × 231 × 50 mm."]},
                    {"titolo": "Ingressi", "voci": ["16 ingressi alto livello, 16 Vrms massimi, impedenza 6 Ω.", "2 ingressi AUX, 3 Vrms massimi.", "AUX IN15–16 e alto livello IN15–16 non si usano insieme."]},
                    {"titolo": "Uscite", "voci": ["16 uscite RCA, 11 Vp-p (4 Vrms) / 47 kΩ.", "Terminale POWER AMP per comandare gli amplificatori esterni."]}],
        "collega": coll(RADIO, v6, v4, PC),
        "sistemi": [sist_proc("P5 DSP Ultra", "16 uscite RCA: fino a 8 coppie di canali verso gli amplificatori."), {"titolo": "Messa in servizio", "passi": passi(
            "Fino a 16 cavi dell'impianto originale sugli ingressi alto livello; IN 1+/IN 1− servono anche per l'accensione in modo HOST.",
            "16 uscite RCA verso gli amplificatori, una coppia per via.",
            ["Accensione", "Modo ACC: segnale di accensione della radio. Modo HOST: il lettore si accende col segnale amplificato su IN 1+/IN 1−."])}],
        "extrasound": X + "goldhorn-p5-dsp-ultra-processore-player-hi-res-16-canali-con-doppi-dac-es9038pro-dsp-tri-core-e-clock-femtosecondo",
        "fonti": [F("pagina Goldhorn P5 DSP Ultra", GH + "dsd-with-dsp/p5dspultra.html"), MAN_P5]},
        ("Goldhorn-P5-DSP-ULTRA.jpg", "Goldhorn P5 DSP Ultra nero, lato delle 16 uscite RCA e lato degli ingressi"), ("Goldhorn-P5-DSP-ULTRA.jpg", "Goldhorn P5 DSP Ultra visto dai due lati"),
        ("Goldhorn-P5-DSP-ULTRA.jpg", "Goldhorn P5 DSP Ultra, pannelli con uscite RCA e ingressi"),
        [("Goldhorn-P5-DSP-ULTRA-dimensioni.jpg", "Disegno quotato del Goldhorn P5 DSP Ultra", "Disegno quotato: 303 × 231 × 50 mm")],
        "B+, GND, ACC, POWER AMP; 16 ingressi alto livello, 2 AUX, 16 uscite RCA.", "Accensione ACC oppure HOST dal segnale sugli ingressi alto livello."))

    # ================= LETTORI CON DSP AMPLIFICATO (U) =================
    out.append(base({"id": 39292, "slug": "goldhorn-p1-dspa", "model": "P1 DSPA", "cat": "U", "tipo_label": "Lettore con DSP amplificato",
        "meta": "Goldhorn P1 DSPA: lettore Hi-Res con DSP a 10 canali e amplificatore a 4 canali integrato, 6 uscite RCA. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore con DSP amplificato", "DSP 10 canali · 4 canali amplificati", "6 RCA · Bluetooth 5.0"],
        "righe": ["Lettore con DSP amplificato", "Quattro altoparlanti più subwoofer attivo", "180 × 140,5 × 36 mm"],
        "intro": ["Il <strong>Goldhorn P1 DSPA</strong> riunisce lettore Hi-Res, DSP a 10 canali e amplificatore a 4 canali: pilota direttamente quattro altoparlanti e, dalle uscite RCA, un subwoofer attivo o altri amplificatori.",
                  "DAC TI PCM1690 con decodifica DSD256; Bluetooth 5.0; collegamento plug & play."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["DSP a 10 canali.", "Amplificatore integrato a 4 canali (potenza non dichiarata da Goldhorn, da confermare).", "DAC TI PCM1690 (24 bit / 192 kHz); DSD256 in hardware.", "Bluetooth 5.0.", "Misure dal disegno Goldhorn: 180 × 140,5 × 36 mm."]},
                    {"titolo": "Ingressi", "voci": ["Ingressi alto livello dalla radio originale (numero da confermare).", "Bluetooth 5.0."]},
                    {"titolo": "Uscite", "voci": ["4 uscite alto livello amplificate.", "6 uscite RCA."]}],
        "collega": coll(RADIO, ALTOP, v4),
        "sistemi": [{"titolo": "Quattro altoparlanti e subwoofer attivo", "apparecchio": "P1 DSPA",
                     "voci": ["Le 4 uscite amplificate pilotano anteriori e posteriori.", "Un'uscita RCA porta il segnale al subwoofer attivo (schema Goldhorn)."],
                     "zone": [{"label": "Anteriori · canali amplificati"}, {"label": "Posteriori · canali amplificati"}, {"label": "Subwoofer attivo · uscita RCA", "tipo": "sub"}]},
                    {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sugli ingressi alto livello.", "4 uscite amplificate agli altoparlanti; RCA verso subwoofer attivo o amplificatori.")}],
        "extrasound": X + "goldhorn-p1-dspa-processore-audio-hi-end-con-dac-integrato",
        "fonti": [F("pagina Goldhorn P1 DSPA", GH + "dsd-with-dsp-amplifier/p1dspa.html"), DOWNLOAD]},
        ("Goldhorn-P1-DSPA.jpg", "Goldhorn P1 DSPA color oro rosa, lato connettori e lato USB"), ("goldhorn-p1-dspa-fronte.jpg", "Goldhorn P1 DSPA, lato con porte USB e connettori"),
        ("Goldhorn-P1-DSPA.jpg", "Goldhorn P1 DSPA, lato con i connettori e le uscite RCA"),
        [("goldhorn-p1-dspa-dimensioni.jpg", "Disegno quotato del Goldhorn P1 DSPA", "Disegno quotato: 180 × 140,5 × 36 mm"),
         ("goldhorn-p1-dspa-schema-1-1.jpg", "Schema del Goldhorn P1 DSPA con quattro altoparlanti e subwoofer attivo via RCA", "Schema Goldhorn: quattro altoparlanti e subwoofer attivo"),
         ("goldhorn-p1-dspa-schema-2-1.jpg", "Schema del Goldhorn P1 DSPA con due vie anteriore, posteriori e subwoofer", "Schema Goldhorn: due vie anteriore, posteriori e subwoofer")],
        "Connettori di alimentazione e alto livello, 6 uscite RCA, porte USB.", "Controllo da app Goldhorn e Bluetooth."))

    out.append(base({"id": 39762, "slug": "goldhorn-p2-dspa-pro", "model": "P2 DSPA PRO", "cat": "U", "tipo_label": "Lettore con DSP amplificato",
        "meta": "Goldhorn P2 DSPA PRO: lettore con DSP a 31 bande e amplificatore 8 × 80 W / 4 Ω max, 8 ingressi alto livello, 8 RCA. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore con DSP · EQ 31 bande", "8 × 80 W / 4 Ω max · classe D", "8 alto livello · 8 RCA · Bluetooth 5.0"],
        "righe": ["Lettore con DSP amplificato", "Impianto a tre vie completo", "16 canali in uscita"],
        "intro": ["Il <strong>Goldhorn P2 DSPA PRO</strong> riunisce lettore, DSP con equalizzatore a 31 bande e amplificatore in classe D da 8 × 80 W / 4 Ω massimi.",
                  "8 ingressi alto livello per la radio originale, 8 uscite amplificate per gli altoparlanti e 8 uscite RCA per subwoofer o amplificatori."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["DSP con equalizzatore a 31 bande.", "Amplificatore classe D, 8 × 80 W / 4 Ω massimi.", "DAC TI PCM1690 (24 bit / 192 kHz).", "Bluetooth 5.0."]},
                    {"titolo": "Ingressi", "voci": ["8 ingressi alto livello.", "Bluetooth 5.0."]},
                    {"titolo": "Uscite", "voci": ["8 uscite alto livello amplificate.", "8 uscite RCA.", "16 canali in totale."]}],
        "collega": coll(RADIO, ALTOP, v4, PC),
        "sistemi": [sist_ampli("P2 DSPA PRO", "8 canali amplificati per anteriori e posteriori a più vie; RCA verso l'amplificatore del subwoofer."),
                    {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sugli 8 ingressi alto livello.", "8 uscite amplificate agli altoparlanti; RCA verso il subwoofer o altri amplificatori.")}],
        "extrasound": X + "goldhorn-p2-dspa-pro-all-in-one-car-dsp-con-amplificatore-8x80w-bluetooth-5-0-e-16-canali-di-uscita",
        "fonti": [F("pagina Goldhorn P2 DSPA PRO", GH + "dsd-with-dsp-amplifier/p2dspapro.html"), DOWNLOAD]},
        ("Goldhorn-P2-DSPA-PRO.jpg", "Goldhorn P2 DSPA PRO rosso visto di tre quarti"), ("Goldhorn-P2-DSPA-PRO-inside.jpg", "Interno del Goldhorn P2 DSPA PRO"),
        ("Goldhorn-P2-DSPA-PRO.jpg", "Goldhorn P2 DSPA PRO, lato uscite e lato porte"),
        [("Goldhorn-P2-DSPA-PRO-dimensioni.jpg", "Disegno quotato del Goldhorn P2 DSPA PRO", "Disegno quotato"),
         ("Goldhorn-P2-DSPA-PRO-esempio.jpg", "Schema del Goldhorn P2 DSPA PRO con tre vie anteriore e posteriore e subwoofer", "Schema Goldhorn: tre vie anteriore e posteriore con subwoofer")],
        "Ingressi alto livello, uscite amplificate, 8 uscite RCA, porte USB.", "Interno: scheda elettronica, trasformatore toroidale e connettori RCA."))

    out.append(base({"id": 40129, "slug": "goldhorn-p3-dspa-plus", "model": "P3 DSPA PLUS", "cat": "U", "tipo_label": "Lettore con DSP amplificato",
        "meta": "Goldhorn P3 DSPA PLUS: lettore con DSP a 20 canali e amplificatore 8 × 80 W + 2 × 150 W / 4 Ω max, 12 ingressi alto livello. Collegamenti e schemi per l'installatore.",
        "chiave": ["Lettore con DSP · 20 canali", "8 × 80 W + 2 × 150 W / 4 Ω max", "12 alto livello · 12 RCA"],
        "righe": ["Lettore con DSP amplificato", "Impianti multicanale di fascia alta", "296 × 217 × 43 mm"],
        "intro": ["Il <strong>Goldhorn P3 DSPA PLUS</strong> riunisce lettore, DSP a 20 canali e amplificatore in classe D a 10 canali: 8 × 80 W e 2 × 150 W / 4 Ω massimi.",
                  "12 ingressi alto livello per sistemi originali multicanale; EQ a 31 bande sulle uscite e regolazione a 5 bande e ritardo sugli ingressi."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["20 canali in uscita.", "Amplificatore classe D a 10 canali: 8 × 80 W + 2 × 150 W / 4 Ω massimi.", "EQ a 31 bande sulle uscite; EQ a 5 bande e ritardo sugli ingressi.", "Funzione OTG per lo smartphone.", "Misure dal disegno Goldhorn: 296 × 217 × 43 mm."]},
                    {"titolo": "Ingressi", "voci": ["12 ingressi alto livello.", "2 ingressi RCA."]},
                    {"titolo": "Uscite", "voci": ["10 uscite alto livello amplificate.", "12 uscite RCA."]}],
        "collega": coll(RADIO, ALTOP, v6, PC),
        "sistemi": [sist_ampli("P3 DSPA PLUS", "8 canali da 80 W per le vie anteriori e posteriori; i 2 canali da 150 W per il subwoofer."),
                    {"titolo": "Messa in servizio", "passi": passi("Cavi dell'impianto originale sui 12 ingressi alto livello.", "10 uscite amplificate agli altoparlanti; 12 RCA verso amplificatori aggiuntivi.")}],
        "extrasound": X + "goldhorn-p3-dspa-plus-processore-dsp-amplificato-hi-res-per-car-audio-top-di-gamma",
        "fonti": [F("pagina Goldhorn P3 DSPA PLUS", GH + "dsd-with-dsp-amplifier/p3dspaplus.html"), DOWNLOAD]},
        ("Goldhorn-P3-DSPA-PLUS.jpg", "Goldhorn P3 DSPA PLUS rosso con alette di raffreddamento"), ("Goldhorn-P3-DSPA-PLUS-interno.jpg", "Interno del Goldhorn P3 DSPA PLUS"),
        ("Goldhorn-P3-DSPA-PLUS.jpg", "Goldhorn P3 DSPA PLUS visto dai due lati"),
        [("Goldhorn-P3-DSPA-PLUS-dimensioni.jpg", "Disegno quotato del Goldhorn P3 DSPA PLUS", "Disegno quotato: 296 × 217 × 43 mm"),
         ("Goldhorn-P3-DSPA-PLUS-car.jpg", "Auto vista dall'alto con altoparlanti e subwoofer di un impianto Goldhorn", "Disposizione degli altoparlanti in auto (Goldhorn)")],
        "Ingressi alto livello e RCA, uscite amplificate, 12 uscite RCA, porte USB.", "Interno: trasformatore toroidale, condensatori e scheda DSP."))

    # ================= DSP AMPLIFICATI (D) =================
    out.append(base({"id": 39376, "slug": "goldhorn-dspa-206", "model": "DSPA 206", "cat": "D", "tipo_label": "DSP amplificato",
        "meta": "Goldhorn DSPA 206: DSP amplificato 4 × 50 W / 4 Ω max in classe AB, 4 ingressi alto livello, 6 uscite RCA. Collegamenti e schemi per l'installatore.",
        "chiave": ["DSP amplificato · classe AB", "4 × 50 W / 4 Ω max", "4 alto livello · 2 RCA · 6 RCA out"],
        "righe": ["DSP amplificato", "Quattro altoparlanti più subwoofer", "Formato compatto"],
        "intro": ["Il <strong>Goldhorn DSPA 206</strong> è un DSP con amplificatore in classe AB da 4 × 50 W / 4 Ω massimi: si collega alla radio originale e pilota direttamente quattro altoparlanti.",
                  "Le 6 uscite RCA portano il segnale a un subwoofer attivo o ad altri amplificatori; Bluetooth 5.0 aptX."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["Amplificatore classe AB, 4 × 50 W / 4 Ω massimi.", "Bluetooth 5.0: aptX, AAC, SBC.", "Taratura da software Goldhorn."]},
                    {"titolo": "Ingressi", "voci": ["4 ingressi alto livello.", "2 ingressi RCA.", "Bluetooth 5.0."]},
                    {"titolo": "Uscite", "voci": ["4 uscite alto livello amplificate.", "6 uscite RCA."]}],
        "collega": coll(RADIO, ALTOP, v4, PC),
        "sistemi": [sist_ampli("DSPA 206", "4 canali amplificati per anteriori e posteriori; RCA verso subwoofer attivo o amplificatore."),
                    {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sui 4 ingressi alto livello, oppure sorgente sui 2 RCA.", "4 uscite amplificate agli altoparlanti; RCA verso il subwoofer.")}],
        "extrasound": X + "goldhorn-dspa-206-processore-dsp-amplificatore-2-in-6-out-per-ottimizzazione-hi-fi",
        "fonti": [F("pagina Goldhorn DSPA 206", GH + "dsp-amplifier/dspa206.html"), F("software DSPA 206 (Goldhorn)", TUNING["206"])]},
        ("Goldhorn-DSP206.jpg", "Goldhorn DSPA 206 nero visto dai due lati"), ("Goldhorn-DSP206.jpg", "Goldhorn DSPA 206 nero"),
        ("Goldhorn-DSP-206-2-sides.jpg", "Goldhorn DSPA 206: pannello con connettori, uscite RCA, remote e USB"), [],
        "Connettore di alimentazione e alto livello, uscite RCA, presa remote e USB.", "Taratura da software Goldhorn su PC."))

    out.append(base({"id": 40450, "slug": "goldhorn-dspa-406-v2", "model": "DSPA 406 V2.0", "cat": "D", "tipo_label": "DSP amplificato",
        "meta": "Goldhorn DSPA 406 V2.0: DSP amplificato classe AB 4 × 65 W / 4 Ω max, EQ 31 bande, 4 ingressi alto livello e 4 RCA. Collegamenti e schemi per l'installatore.",
        "chiave": ["DSP amplificato · EQ 31 bande", "4 × 65 W / 4 Ω max · classe AB", "4 alto livello · 4 RCA · USB-OTG"],
        "righe": ["DSP amplificato", "Quattro altoparlanti più subwoofer", "6 uscite RCA"],
        "intro": ["Il <strong>Goldhorn DSPA 406 V2.0</strong> è un DSP con equalizzatore a 31 bande e amplificatore in classe AB a 4 canali: 4 × 65 W / 4 Ω massimi, 4 × 30 W di potenza nominale secondo la descrizione Goldhorn.",
                  "4 ingressi alto livello e 4 RCA, ingresso USB-OTG per lo smartphone, 6 uscite RCA; Bluetooth 5.0 aptX HD."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["EQ a 31 bande.", "Classe AB: 4 × 65 W / 4 Ω massimi; 4 × 30 W nominali.", "Bluetooth 5.0: aptX HD, aptX, AAC, SBC."]},
                    {"titolo": "Ingressi", "voci": ["4 ingressi alto livello.", "4 ingressi RCA.", "1 ingresso USB-OTG."]},
                    {"titolo": "Uscite", "voci": ["4 uscite alto livello amplificate.", "6 uscite RCA."]}],
        "collega": coll(RADIO, ALTOP, v4, PC),
        "sistemi": [sist_ampli("DSPA 406", "4 canali amplificati per anteriori e posteriori; RCA verso subwoofer attivo o amplificatore."),
                    {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sui 4 ingressi alto livello, oppure sorgente sui 4 RCA o su USB-OTG.", "4 uscite amplificate agli altoparlanti; 6 RCA verso subwoofer e amplificatori.")}],
        "extrasound": X + "goldhorn-dspa-406-processore-dsp-amplificato-4x65w-con-bluetooth-5-0-per-car-audio",
        "fonti": [F("pagina Goldhorn DSPA 406 V2.0", GH + "dsp-amplifier/dspa406v2.0.html"), F("software DSPA 406 (Goldhorn)", TUNING["406"])]},
        ("Goldhorn-DSPA-406.jpg", "Goldhorn DSPA 406 nero visto dai due lati"), ("Goldhorn-DSPA-406-angolato.jpg", "Goldhorn DSPA 406 dal lato delle sei uscite RCA"),
        ("Goldhorn-DSPA-406.jpg", "Goldhorn DSPA 406: ingressi e connettore, uscite RCA e USB"), [],
        "Ingressi alto livello e connettore di alimentazione, 6 uscite RCA, USB.", "Sei uscite RCA dorate."))

    out.append(base({"id": 39799, "slug": "goldhorn-dspa-816-pro", "model": "DSPA 816 PRO", "cat": "D", "tipo_label": "DSP amplificato",
        "meta": "Goldhorn DSPA 816 PRO: DSP amplificato classe D 8 × 80 W / 4 Ω max, 16 canali DSP, ingressi ottico e coassiale. Collegamenti e schemi per l'installatore.",
        "chiave": ["DSP amplificato · EQ 31 bande", "8 × 80 W / 4 Ω max · classe D", "Ottico · coassiale · 8 RCA out"],
        "righe": ["DSP amplificato", "Impianto multivia completo", "16 canali DSP"],
        "intro": ["Il <strong>Goldhorn DSPA 816 PRO</strong> è un DSP a 16 canali con equalizzatore a 31 bande e amplificatore in classe D da 8 × 80 W / 4 Ω massimi.",
                  "Ingressi digitali ottico e coassiale fino a 192 kHz / 24 bit, 8 uscite RCA, Bluetooth 5.0 aptX HD e sistema di protezione EPS."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["16 canali DSP; EQ a 31 bande.", "Classe D, 8 × 80 W / 4 Ω massimi.", "Protezione EPS (Error Protection System).", "Bluetooth 5.0: aptX HD, aptX, AAC, SBC."]},
                    {"titolo": "Ingressi", "voci": ["1 ottico e 1 coassiale fino a 192 kHz / 24 bit.", "Ingressi alto livello (numero da confermare).", "Bluetooth 5.0."]},
                    {"titolo": "Uscite", "voci": ["8 uscite amplificate.", "8 uscite RCA."]}],
        "collega": coll(RADIO, ALTOP, v4, PC),
        "sistemi": [sist_ampli("DSPA 816 PRO", "8 canali amplificati per le vie anteriori e posteriori; RCA verso l'amplificatore del subwoofer."),
                    {"titolo": "Messa in servizio", "passi": passi("Radio originale sugli ingressi alto livello, oppure lettore Hi-Res sull'ottico o sul coassiale.", "8 uscite amplificate agli altoparlanti; 8 RCA verso subwoofer e amplificatori.")}],
        "extrasound": X + "goldhorn-dspa-816-pro-dsp-amplificatore-8x80-w-con-16-uscite-bluetooth-5-0-e-ingressi-ottico-coassiale",
        "fonti": [F("pagina Goldhorn DSPA 816 Pro", GH + "dsp-amplifier/dspa816prov1.1.html"), F("software DSPA 816 Pro (Goldhorn)", TUNING["816"])]},
        ("Goldhorn-DSPA-816-PRO.jpg", "Goldhorn DSPA 816 PRO nero visto dai due lati"), ("Goldhorn-DSPA-816-PRO-RCA.jpg", "Goldhorn DSPA 816 PRO con le alette di raffreddamento e le uscite RCA"),
        ("Goldhorn-DSPA-816-PRO.jpg", "Goldhorn DSPA 816 PRO: uscite RCA e porte, connettori alto livello e ingressi digitali"), [],
        "Connettori alto livello, ingressi digitali, uscite RCA e porte.", "Alette di raffreddamento sui lati: serve spazio intorno per l'aria."))

    out.append(base({"id": 41063, "slug": "goldhorn-dspa-1216-plus", "model": "DSPA 1216 Plus", "cat": "D", "tipo_label": "DSP amplificato",
        "meta": "Goldhorn DSPA 1216 Plus: DSP amplificato 8 × 80 W + 4 × 150 W / 4 Ω max, 16 ingressi alto livello, 16 uscite RCA. Collegamenti e schemi per l'installatore.",
        "chiave": ["DSP amplificato · 24 canali in uscita", "8 × 80 W + 4 × 150 W / 4 Ω max", "16 alto livello · ottico · coassiale"],
        "righe": ["DSP amplificato", "Impianti multicanale su radio originale", "1100 W totali"],
        "intro": ["Il <strong>Goldhorn DSPA 1216 Plus</strong> è un DSP amplificato con 12 uscite alto livello (8 × 80 W e 4 × 150 W / 4 Ω massimi, 1100 W totali) e 16 uscite RCA.",
                  "16 ingressi alto livello per i sistemi originali multicanale, 2 AUX, ottico, coassiale e Bluetooth; le uscite I/J e K/L si possono unire a ponte (BLT)."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["24 canali in uscita; 1100 W totali.", "8 × 80 W + 4 × 150 W / 4 Ω massimi.", "Uscite I/J e K/L collegabili a ponte (BLT) dal software.", "Taratura da software Goldhorn su PC."]},
                    {"titolo": "Ingressi", "voci": ["16 ingressi alto livello.", "2 ingressi AUX.", "Ottico e coassiale; Bluetooth.", "RCA IN15–16 e alto livello IN15–16 non si usano insieme."]},
                    {"titolo": "Uscite", "voci": ["12 uscite alto livello amplificate (OutA–OutL).", "16 uscite RCA (OutA–OutP)."]}],
        "collega": coll(RADIO, ALTOP, v6, PC),
        "sistemi": [sist_ampli("DSPA 1216 Plus", "8 canali da 80 W per le vie anteriori e posteriori; i canali da 150 W, anche a ponte, per il subwoofer."),
                    {"titolo": "Messa in servizio", "passi": passi("Cavi dell'impianto originale sui 16 ingressi alto livello; lettore Hi-Res su ottico o coassiale.", "12 uscite amplificate agli altoparlanti; 16 RCA verso amplificatori aggiuntivi.")}],
        "extrasound": X + "goldhorn-dspa-1216-plus-amplificatore-dsp-multicanale-per-car-audio",
        "fonti": [F("pagina Goldhorn DSPA 1216 Plus", GH + "dsp-amplifier/dspa1216plus.html"), F("software DSPA 1216 Plus (Goldhorn)", TUNING["1216"])]},
        ("Goldhorn-DSPA-1216-Plus.jpg", "Due Goldhorn DSPA 1216 Plus neri visti dai due lati"), ("Goldhorn-DSPA-1216-Plus-laterale.jpg", "Goldhorn DSPA 1216 Plus di tre quarti con uscite RCA, ingressi digitali e porte USB"),
        ("Goldhorn-DSPA-1216-Plus.jpg", "Goldhorn DSPA 1216 Plus, lato delle 16 uscite RCA e lato opposto"), [],
        "16 uscite RCA, ingressi digitali, porte USB e connettori alto livello.", "Ingressi digitali ottico e coassiale sul pannello."))

    out.append(base({"id": 49720, "slug": "goldhorn-dspa-2416-ultra", "model": "DSPA 2416 Ultra", "cat": "D", "tipo_label": "DSP amplificato",
        "meta": "Goldhorn DSPA 2416 Ultra: DSP amplificato 20 × 80 W + 4 × 150 W / 4 Ω max, 24 ingressi alto livello, 16 uscite RCA. Collegamenti e schemi per l'installatore.",
        "chiave": ["DSP amplificato · 36 canali DSP", "20 × 80 W + 4 × 150 W / 4 Ω max", "24 alto livello · 16 RCA"],
        "righe": ["DSP amplificato", "Sistemi originali premium multicanale", "24 uscite amplificate"],
        "intro": ["Il <strong>Goldhorn DSPA 2416 Ultra</strong> è il DSP amplificato più grande della gamma: 24 uscite amplificate (20 × 80 W e 4 × 150 W / 4 Ω massimi) e 16 uscite RCA.",
                  "24 ingressi alto livello per i sistemi originali con molti canali; loudness dinamica Goldhorn."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["36 canali DSP in uscita.", "20 × 80 W + 4 × 150 W / 4 Ω massimi.", "Loudness dinamica Goldhorn."]},
                    {"titolo": "Ingressi", "voci": ["24 ingressi alto livello.", "2 ingressi RCA."]},
                    {"titolo": "Uscite", "voci": ["24 uscite alto livello amplificate.", "16 uscite RCA."]}],
        "collega": coll(RADIO, ALTOP, v6, PC),
        "sistemi": [sist_ampli("DSPA 2416 Ultra", "20 canali da 80 W per tutte le vie; i 4 canali da 150 W per i subwoofer."),
                    {"titolo": "Messa in servizio", "passi": passi("Cavi dell'impianto originale sui 24 ingressi alto livello.", "24 uscite amplificate agli altoparlanti; 16 RCA verso amplificatori aggiuntivi.")}],
        "extrasound": X + "goldhorn-dspa-2416-ultra-dsp-amplificato-24-canali-per-car-audio",
        "fonti": [F("pagina Goldhorn DSPA 2416 Ultra", GH + "dsp-amplifier/dspa2416ultra.html"), F("software DSPA 2416 Ultra (Goldhorn)", TUNING["2416"])]},
        ("goldhorn-dspa-2416-ultra-fronte.jpg", "Goldhorn DSPA 2416 Ultra nero visto di fronte con le 16 uscite RCA"), ("goldhorn-dspa-2416-ultra-tre-quarti.jpg", "Goldhorn DSPA 2416 Ultra di tre quarti"),
        ("goldhorn-dspa-2416-ultra-fronte.jpg", "Goldhorn DSPA 2416 Ultra: 16 uscite RCA al centro, alette di raffreddamento ai lati"), [],
        "16 uscite RCA e connettori laterali.", "Uscite RCA e connettori sui lati."))

    out.append(base({"id": 49738, "slug": "goldhorn-ae280", "model": "AE280", "cat": "D", "tipo_label": "DSP amplificato Ethernet",
        "meta": "Goldhorn AE280: DSP amplificato con interfaccia Ethernet 100BASE-T1 per BMW Serie G Harman Kardon, 12 × 80 W + 4 × 150 W / 4 Ω max. Schemi per l'installatore.",
        "chiave": ["DSP amplificato · Ethernet 100BASE-T1", "12 × 80 W + 4 × 150 W / 4 Ω max", "BMW Serie G Harman Kardon"],
        "righe": ["DSP amplificato Ethernet", "BMW Serie G con Harman Kardon", "331 × 217 × 43 mm"],
        "intro": ["Il <strong>Goldhorn AE280</strong> è un DSP amplificato per le BMW Serie G con impianto Harman Kardon: riceve l'audio dalla rete Ethernet 100BASE-T1 dell'auto, con installazione plug & play specifica per il veicolo.",
                  "24 canali DSP: 12 uscite da 80 W e 4 da 150 W / 4 Ω massimi, 2 uscite BLT da 200 W / 4 Ω massimi, 16 uscite RCA."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["24 canali DSP.", "12 × 80 W + 4 × 150 W / 4 Ω massimi; 2 uscite BLT da 200 W / 4 Ω massimi.", "Installazione plug & play specifica per il veicolo.", "Misure dal disegno Goldhorn: 331 × 217 × 43 mm."]},
                    {"titolo": "Ingressi", "voci": ["Interfaccia Ethernet 100BASE-T1 dell'auto.", "Ingressi digitali e Bluetooth: vedi immagine Goldhorn (da confermare)."]},
                    {"titolo": "Uscite", "voci": ["16 uscite alto livello amplificate.", "16 uscite RCA."]}],
        "collega": coll({"titolo": "BMW Serie G Harman Kardon", "icona": "rete", "voci": ["Collegamento alla rete Ethernet 100BASE-T1 dell'auto.", "Prima dell'ordine: verificare modello e impianto dell'auto con Goldhorn."]}, ALTOP, PC),
        "sistemi": [{"titolo": "BMW Serie G con impianto Harman Kardon", "apparecchio": "AE280",
                     "voci": ["Il segnale arriva in digitale dalla rete Ethernet dell'auto, senza ingressi alto livello.", "Le uscite amplificate pilotano gli altoparlanti; le uscite BLT i woofer o i subwoofer."],
                     "zone": [{"label": "Anteriori · tweeter e midrange"}, {"label": "Posteriori e centrale"}, {"label": "Woofer e subwoofer · uscite BLT", "tipo": "sub"}]},
                    {"titolo": "Messa in servizio", "passi": passi("Collegamento plug & play sulla rete Ethernet 100BASE-T1 dell'auto.", "16 uscite amplificate agli altoparlanti; 16 RCA per amplificatori aggiuntivi.")}],
        "extrasound": X + "goldhorn-ae280-dsp-amplificato-ethernet-bmw-harman-kardon",
        "fonti": [F("pagina Goldhorn AE280", GH + "ethernet-dsp-amplifier/ae280.html"), DOWNLOAD]},
        ("goldhorn-ae280-fronte-retro.jpg", "Due Goldhorn AE280 neri visti dai due lati"), ("goldhorn-ae280-caratteristiche.jpg", "Riepilogo grafico delle funzioni del Goldhorn AE280"),
        ("goldhorn-ae280-vista-tre-quarti.jpg", "Goldhorn AE280 di tre quarti con le uscite RCA e i connettori laterali"),
        [("goldhorn-ae280-misure.jpg", "Disegno quotato del Goldhorn AE280", "Disegno quotato: 331 × 217 × 43 mm")],
        "16 uscite RCA e connettori laterali.", "Riepilogo Goldhorn: Ethernet 100BASE-T1, doppio DSP ADI, 16 uscite amplificate, 16 RCA, uscite BTL."))

    # ================= PROCESSORI DSP (X) =================
    out.append(base({"id": 42374, "slug": "goldhorn-dsp-10", "model": "DSP 10", "cat": "X", "tipo_label": "Processore DSP",
        "meta": "Goldhorn DSP 10: processore DSP a 10 canali per auto, 8 ingressi alto livello, 10 uscite RCA, Bluetooth 5.0. Collegamenti e schemi per l'installatore.",
        "chiave": ["Processore DSP · 10 canali", "8 ingressi alto livello", "10 uscite RCA · Bluetooth 5.0"],
        "righe": ["Processore DSP", "Radio originale e amplificatori esterni", "10 uscite RCA"],
        "intro": ["Il <strong>Goldhorn DSP 10</strong> è un processore DSP a 10 canali senza amplificazione: prende il segnale della radio originale dagli 8 ingressi alto livello e lo divide sulle 10 uscite RCA verso gli amplificatori.",
                  "Bluetooth 5.0 aptX HD; loudness dinamica e surround SKYATOM."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["Processore a 10 canali.", "Loudness dinamica e surround SKYATOM.", "Bluetooth 5.0: aptX HD, aptX, AAC, SBC."]},
                    {"titolo": "Ingressi", "voci": ["8 ingressi alto livello.", "Bluetooth 5.0."]},
                    {"titolo": "Uscite", "voci": ["10 uscite RCA."]}],
        "collega": coll(RADIO, v6, v4, PC),
        "sistemi": [sist_proc("DSP 10", "10 uscite RCA: fino a 5 coppie di canali verso gli amplificatori."),
                    {"titolo": "Messa in servizio", "passi": passi("Cavi degli altoparlanti originali sugli 8 ingressi alto livello.", "10 uscite RCA verso gli amplificatori, una coppia per via.")}],
        "extrasound": X + "goldhorn-dsp-10-processore-audio-dsp-digitale-hi-fi-10-canali",
        "fonti": [F("pagina Goldhorn DSP10", GH + "stand-alone/dsp10.html"), DOWNLOAD]},
        ("GoldHornAudio-DSP-10.jpg", "Due Goldhorn DSP 10 neri, lato uscite RCA e lato connettori"), ("GoldHornAudio-DSP-10-connessioni.jpg", "Riepilogo grafico delle funzioni del Goldhorn DSP 10"),
        ("GoldHornAudio-DSP-10.jpg", "Goldhorn DSP 10, lato uscite RCA e lato connettori"), [],
        "10 uscite RCA e connettori alto livello.", "Riepilogo Goldhorn delle funzioni."))

    out.append(base({"id": 49695, "slug": "goldhorn-dsp16-ultra", "model": "DSP16 Ultra", "cat": "X", "tipo_label": "Processore DSP",
        "meta": "Goldhorn DSP16 Ultra: processore DSP con DSP ADI a 3 core, 2 DAC ES9038Pro, 16 ingressi alto livello e 16 uscite RCA. Collegamenti e schemi per l'installatore.",
        "chiave": ["Processore DSP · ADI 3 core", "16 ingressi alto livello", "16 uscite RCA · 2 DAC ES9038Pro"],
        "righe": ["Processore DSP", "Impianti multivia con amplificatori esterni", "16 uscite RCA"],
        "intro": ["Il <strong>Goldhorn DSP16 Ultra</strong> è un processore DSP senza amplificazione: 16 ingressi alto livello e 16 uscite RCA verso gli amplificatori.",
                  "DSP ADI a 3 core a 295 MHz, 2 DAC ES9038Pro, clock a femtosecondi, ritardo a passi di 0,005 ms; risposta in uscita 10 Hz – 80 kHz."],
        "colonne": [{"titolo": "Caratteristiche", "voci": ["DSP ADI a 3 core, 295 MHz.", "2 DAC ES9038Pro (32 bit / 768 kHz PCM); clock a femtosecondi.", "Ritardo a passi di 0,005 ms.", "Risposta in uscita 10 Hz – 80 kHz.", "Collegamento smartphone con OTG."]},
                    {"titolo": "Ingressi", "voci": ["16 ingressi alto livello."]},
                    {"titolo": "Uscite", "voci": ["16 uscite RCA."]}],
        "collega": coll(RADIO, v6, v4, PC),
        "sistemi": [sist_proc("DSP16 Ultra", "16 uscite RCA: fino a 8 coppie di canali verso gli amplificatori."),
                    {"titolo": "Messa in servizio", "passi": passi("Cavi dell'impianto originale sui 16 ingressi alto livello.", "16 uscite RCA verso gli amplificatori, una coppia per via.")}],
        "extrasound": X + "goldhorn-dsp16-ultra-processore-dsp-16-canali-con-doppio-dac-es9038pro",
        "fonti": [F("pagina Goldhorn DSP16 Ultra", GH + "stand-alone/dsp16ultra.html"), DOWNLOAD]},
        ("goldhorn-dsp16-ultra-uscite-rca.jpg", "Goldhorn DSP16 Ultra nero dal lato delle 16 uscite RCA"), ("goldhorn-dsp16-ultra-luce-rossa.jpg", "Goldhorn DSP16 Ultra su un piano scuro"),
        ("goldhorn-dsp16-ultra-pannello-ingressi.jpg", "Goldhorn DSP16 Ultra dal lato degli ingressi: porte USB, connettori alto livello e alimentazione"),
        [("goldhorn-dsp16-ultra-uscite-rca.jpg", "Goldhorn DSP16 Ultra, lato delle 16 uscite RCA", "Lato uscite RCA")],
        "Lato ingressi: porte USB, connettori alto livello, ingressi digitali e alimentazione.", "Taratura da software Goldhorn."))

    # ================= AMPLIFICATORI (V) =================
    for (pid, slug, model, ch, w, img, exu) in (
        (49732, "goldhorn-virtuoso-v4-145ab", "Virtuoso V4.145AB", 4, 145, "goldhorn-virtuoso-v4-150ab", "goldhorn-virtuoso-v4-150ab-amplificatore-classe-ab-4-canali"),
        (49735, "goldhorn-virtuoso-v6-130ab", "Virtuoso V6.130AB", 6, 130, "goldhorn-virtuoso-v6-130ab", "goldhorn-virtuoso-v6-130ab-amplificatore-classe-ab-6-canali")):
        gain = f"{img}-gain-ingressi.jpg" if ch == 4 else f"{img}-guadagno-ingressi.jpg"
        lato = f"{img}-connettori-lato.jpg" if ch == 4 else f"{img}-fronte-retro.jpg"
        zone = [{"label": "Canali 1–2 · anteriori"}, {"label": "Canali 3–4 · posteriori"}] + ([{"label": "Canali 5–6 · subwoofer", "tipo": "sub"}] if ch == 6 else [])
        nota = " Su extrasound.it compare come V4.150AB: il nome Goldhorn è V4.145AB." if ch == 4 else ""
        out.append(base({"id": pid, "slug": slug, "model": model, "cat": "V", "tipo_label": "Amplificatore car audio",
            "meta": f"Goldhorn {model}: amplificatore classe AB {ch} × {w} W / 4 Ω a 14,4 V, alimentazione 11–16 V. Collegamenti e schemi per l'installatore.",
            "chiave": [f"{ch} canali · classe AB", f"{ch} × {w} W / 4 Ω · 14,4 V", "11–16 V · S/N > 105 dB(A)"],
            "righe": ["Amplificatore", "Dopo un processore DSP", "400 × 217 × 57 mm"],
            "intro": [f"Il <strong>Goldhorn {model}</strong> è un amplificatore in classe AB a {ch} canali: {ch} × {w} W / 4 Ω a 14,4 V con THD+N ≤ 1%.{nota}",
                      f"{ch} ingressi RCA, ciascuno con il suo potenziometro di guadagno: si collega alle uscite RCA di un processore DSP."],
            "colonne": [{"titolo": "Caratteristiche", "voci": [f"{ch} × {w} W / 4 Ω a 14,4 V, THD+N ≤ 1%.", "Risposta 20 Hz – 100 kHz.", "S/N > 105 dB (A); THD+N ≤ 0,01%.", "Alimentazione 11–16 V DC.", "Misure dal disegno Goldhorn: 400 × 217 × 57 mm."]},
                        {"titolo": "Ingressi", "voci": [f"{ch} ingressi RCA con regolazione del guadagno per canale.", "Livello del segnale 1,4 – 7 Vp-p."]},
                        {"titolo": "Uscite", "voci": [f"{ch} uscite altoparlanti.", "Morsetti di alimentazione sul lato connettori."]}],
            "collega": coll(dsp16, dsp10, ALTOP),
            "sistemi": [{"titolo": "Dopo un processore DSP", "apparecchio": model,
                         "voci": ["Ingressi RCA dalle uscite del processore, una coppia di canali per via.", "Guadagno di ogni canale regolato sul livello del processore."],
                         "zone": zone},
                        {"titolo": "Messa in servizio", "passi": passi("Uscite RCA del processore sugli ingressi RCA; guadagni al minimo prima della taratura.", "Uscite altoparlanti verso le vie: polarità rispettata.",
                                                                       [["Accensione", "Dal comando remoto (REM) del processore: l'amplificatore si accende e si spegne con l'impianto."],
                                                                        ["Guadagno", "Alzare il guadagno di ogni canale fino al livello del processore, senza distorsione."],
                                                                        ["Taratura", "Crossover, ritardi ed equalizzazione si regolano nel processore a monte; sull'amplificatore solo il guadagno."]])}],
            "extrasound": X + exu,
            "fonti": [F(f"pagina Goldhorn {model}", GH + f"virtuoso-amplifier/virtuosoamplifier-{'v4.145ab' if ch == 4 else 'v6.130ab'}.html")]},
            (f"{img}-fronte-retro.jpg", f"Due Goldhorn {model} neri visti dai due lati"), (gain, f"Gli ingressi RCA del Goldhorn {model} con i potenziometri di guadagno"),
            (lato, f"Goldhorn {model} dal lato dei connettori: alimentazione, uscite altoparlanti e ingressi RCA"),
            [(f"{img}-misure.jpg", f"Disegno quotato del Goldhorn {model}", "Disegno quotato: 400 × 217 × 57 mm"),
             (f"{img}-componenti.jpg", f"Componenti interni del Goldhorn {model}", "Interno: condensatori ELNA e WIMA, operazionali TI OPA1612, doppio toroidale")],
            "Alimentazione, uscite altoparlanti e ingressi RCA dorati.", "Un potenziometro di guadagno per ogni ingresso, da MIN a MAX."))
    print("\n".join(out))


if __name__ == "__main__":
    main()
