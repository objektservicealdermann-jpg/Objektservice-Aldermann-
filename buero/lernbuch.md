# Lernbuch des Büros

Hier schreibt jeder Helfer nach seinem Einsatz kurz rein, was er gelernt oder bemerkt hat.
Vor jedem Einsatz lesen. Keine Kundendaten (Namen, Adressen, Telefonnummern) – dieses Repository ist öffentlich.
Grundregeln stehen in CLAUDE.md und werden nur vom Inhaber geändert.

Format: `JJJJ-MM-TT · Helfer · Erkenntnis`

---

2026-11-19 · Einrichtung · Inhaber möchte Social-Media-Texte persönlich, Wir-Form, ohne Emoji-Listen, Unterschrift „Ihr Team von Objektservice Aldermann“.
2026-11-19 · Einrichtung · Inhaber will Instagram-Inhalte vor dem Posten sehen; gezeichnete Erklär-Videos mit Ton kommen gut an.
2026-11-19 · Einrichtung · Google-Profil hatte vor dem Start fast keine Aufrufe (2 in 30 Tagen) – Ausgangswert zum Vergleich.
2026-11-19 · Inhaber · Video-Idee mit Potenzial: „Wer findet den Fehler?“ – Fotos/Videos von typischen Fehlern an Objekten (falsch montiert, schlecht geschnitten, Gefahrenstellen). Ablauf: Bild zeigen + Countdown, dann Auflösung mit rotem Kreis, kurzer Erklärung und Tipp. Ohne erkennbare Adressen, Gesichter oder Firmennamen; nur mit Erlaubnis des Eigentümers. Bis echte Fotos da sind: gezeichnete Varianten.
2026-11-19 · Inhaber · Kein Werbebudget gewünscht. Hausverwaltungen immer persönlich anschreiben: „Sehr geehrtes Team von <Name der Hausverwaltung>“.
2026-11-19 · Postfach · Erster Lauf: Inhaber fragt auch selbst bei größeren Hausmeister-/Facility-Firmen nach Subunternehmer-Zusammenarbeit an – Antworten und Abwesenheitsnotizen nachhalten und an Rückmeldung erinnern. Viel Rauschen durch Job-Mails (HeyJobs, LinkedIn-Jobs).
2026-11-19 · Inhaber · Vor Akquise-Briefen immer prüfen, ob die Firma schon Kunde/Kontakt ist (Angebote/Rechnungen in Gmail bzw. Billdu). Inhaber erstellt Angebote/Rechnungen bisher mit Billdu (Nummernkreis Angebote AGB-0xxx).
2026-11-19 · Scout · Stellenanzeigen von Hausverwaltungen für Hausmeister (mit Garten/Winterdienst) sind gute Akquise-Signale: dort besteht Bedarf – externen Service anbieten.

- 19.11.2026: Rahmenvertrag-Vorschlag für Stammkunden aus den echten Rechnungsstunden ableiten (Durchschnitt pro Monat), zwei Pakete anbieten, Absage-Regel (7 Tage verschiebbar, kurzfristig = erbracht) gegen Arbeitsausfall.
- 19.11.2026: Gmail-App (iPhone) ignoriert display:none beim Bearbeiten von Entwürfen → beide Signatur-Logos sichtbar. Lösung: in Gmail-Entwürfen nur ein Logo (hell, mit weißer Kontur).
- 19.11.2026: Gezeichnete Strichmännchen-Reels (Winterdienst, Schranktür, Küche) kamen beim Inhaber und seiner Freundin NICHT an: "nicht ansprechend, nicht lustig genug". Formulierung "Schreiner-Modus" geht gar nicht. Künftig: erst Beispiel-Reel/Stil vom Inhaber holen, bevorzugt echte Handyaufnahmen mit Texten/Musik schneiden statt Zeichnungen.
- 20.11.2026: Erste feste Pflegeobjekte beauftragt (2 Mehrfamilienhäuser, Jülich, Start 12/2026 und 02/2027). Was geholfen hat: je Haus ein eigenes Angebot, Intervalle gemeinsam am Telefon klären, saisonale Arbeiten auf 12 Monate verteilen, Option „monatlich oder auf einen Schlag“ anbieten.
- 20.11.2026: Vergleichsangebot exakt nach Leistungsverzeichnis des Kunden (jede Position einzeln, „inklusive“/„nach Aufwand“ markiert) + Recherche zum Objekt (Größe, Abfuhrplan) → Kunde will wechseln, wir liegen knapp unter dem bisherigen Dienstleister. Preis über Zeitansätze/Häufigkeiten angepasst, Stundensatz gehalten.
- 20.11.2026 · Wochenpflege: Website komplett erreichbar (alle Seiten 200). Google-Profil 13.–19.11.: 7 Aufrufe, 11 Website-Klicks, 0 Anrufe – Google-Daten kommen mit ein paar Tagen Verzögerung. Wochen-Routine schlägt noch gezeichnete Reels vor: laut Inhaber-Regel (19.11.) ausgelassen, stattdessen nur Bild-Beitrag + 2 Stories ohne Preise.
- 20.11.2026: Zaun-Angebot nach Video/Fotos vom Inhaber erstellt. Erst Stückliste klären (Elemente, Doppelpfosten, Tor), dann Materialpreise beim Baumarkt prüfen (OBI-Seite abrufbar, Bauhaus/Hornbach blocken). Rustikale T&J-Elemente nehmen, nicht die dünnen Billig-Elemente. Pfosten bei niedrigem Jägerzaun einschlagen statt einbetonieren.
- 23.11.2026: Neuer Helfer „Kleinanzeigen-Betreuung“ (Mo–Sa 12:41/18:41): liest Kleinanzeigen-Benachrichtigungen in Gmail und schreibt Antworten zum Kopieren – kein Zugang zum Konto selbst. Instagram-Bilder jetzt mit großem Logo oben mittig ohne Hintergrund (marketing/insta_bild.py), gefiel dem Inhaber besser.
- 23.11.2026: Scroll-Geschichte mit vielen Effekten (wanderndes Logo, Sticky-Kapitel, Clip-Path, Parallax) auf der Startseite ging live und wurde vom Inhaber sofort zurückgenommen: „Seite hängt total“. Lehre: Schwere Scroll-Effekte nie direkt live stellen, erst auf echtem Handy testen lassen (Vorschau-Link), Performance vor Effekte. Bild und Text müssen immer zusammenpassen.

## 23.11.2026 – Besucherstatistik PostHog
- PostHog nur cookieless (cookieless_mode always, Projekt-Einstellung „stateful“), Bibliothek selbst hosten (keine externen Skripte), erst nach dem Seitenladen starten (Seite bleibt schnell).
- Datenschutz-Änderungen nur mit OK des Inhabers (hier erteilt). Für Tests im Headless-Browser filtert PostHog Bots heraus – das ist kein Fehler auf der Website.
- Neue Werkzeuge: Firecrawl (Webseiten auslesen, z. B. eBay/Amazon-Gebühren), PostHog (Statistik).

## 24.11.2026 – Mehrere Häuser, ein Angebot?
- Bei Anfragen für mehrere zusammenhängende Häuser vorab fragen, ob ein Gesamtangebot oder je Haus ein eigenes Angebot gewünscht ist. Wunsch des Kunden geht vor die Standardregel „je Haus ein Angebot“.
- Briefe an Hausverwaltungen bringen Antworten per E-Mail – schnell (am selben Abend) antworten wirkt sehr gut.

## 24.11.2026 – Google-Beitrag + Profilzahlen
- Beitrag „Reparatur & Montage vom Schreiner“ veröffentlicht (Foto Türrahmen, Knopf Mehr erfahren).
- Profil letzte 7 Tage: 12× gesehen, 2 Website-Klicks, 0 Anrufe (Vorwoche 16.–22.11.: 16× gesehen, 9 Website-Klicks). Google meldet mit 2–3 Tagen Verzug, daher noch nicht vergleichbar. Erkenntnis: Profil ist noch klein – Bewertungen und Verzeichniseinträge sind der wichtigste Hebel.
- 24.11.2026 · Video-Creator: Für echte Handyvideos gibt es jetzt marketing/reel_video.py (Clip zuschneiden auf 1080x1920, Logo oben, Texte aus JSON, Schlusskarte, eigene Musik, Originalton und Metadaten raus). Danach mit crf 25 nachkomprimieren, sonst wird die Datei ~36 MB groß.
- 24.11.2026 · Kleinanzeigen: Es sind nur 2 Anzeigen gleichzeitig online möglich (Info Inhaber). Deshalb Leistungen in Kombi-Anzeigen bündeln und saisonal tauschen (Winter: Winterdienst + Kleine Aufträge; ab März: Garten/Hecke).
- 25.11.2026 · Fahrzeugfolierung: Eigene Foto-Entwürfe (Zeichnung und Foto-Montage) kamen beim Inhaber nicht an. Künftig keine Folierungs-Entwürfe selbst bauen, sondern Briefing + Logo-Dateien für einen Profi-Folierer vorbereiten. Vorgaben des Inhabers: Schwarz/Rot, Farbverlauf vom Besch-Blau ins Rot, beide Logos gut sichtbar, Stil kantig wie Beispiel-Foto.

## 25.11.2026 – Ablage
- Angebote/Rechnungen als private Artifact-Seite mit PDFs als Seiten-Dateien: Öffnen + „Sichern“ (downloads-Capability). Bild-Rechnungen vorher in PDF umwandeln.
- Der Inhaber konnte PDFs über normale Links in der Artifact-Seite NICHT öffnen. Lösung: PDF mit pdf.js direkt in der Seite anzeigen (disableFontFace:true, sonst Kästchen statt Text) + downloads-Capability. ZIP mit Ordnern für die Dateien-App als Alternative.
- Mängellisten (26.11.2026): Einheiten immer als „Wohnung X“ bezeichnen (nicht „Nr. X“). Je Wohnung eine eigene Liste, Fotos nummeriert und den Punkten zugeordnet, Formulierung sachlich („Für die Ausbesserung ist das jeweilige Gewerk zuständig“).
- 27.11.2026 Wochenpflege: Echte Einsätze (Neubau-Endreinigung, Möbelaufbau) direkt als neue Leistung auf die Website und in Social Media übernehmen – das zeigt, was wir wirklich machen.

## 01.12.2026 – Google-Beitrag + Profilzahlen
- Beitrag „Vorher/Nachher Balkon“ veröffentlicht (Foto balkon-nachher.jpg, Knopf Anrufen).
- Profil letzte 7 Tage: 3× gesehen, 3 Website-Klicks, 0 Anrufe (Vorwoche: 12× gesehen, 2 Website-Klicks). Weniger Einblendungen, aber jeder, der das Profil gesehen hat, ist auch auf die Website. Erkenntnis: Das Profil wird ohne Bewertungen kaum ausgespielt – Bewertungen bleiben der wichtigste Hebel, Beiträge allein bringen wenig Reichweite.

- 03.12.2026 (Postfach): Kommt ein unterschriebener Auftrag als Foto per Mail zurück, sofort an drei Stellen eintragen: Angebot im Rechnungsprogramm auf „angenommen“ (Foto als PDF ablegen), Kommandozentrale auf „beauftragt“, neues Objekt im Objektbuch. Danach den Inhaber fragen, wann die Pauschale abgerechnet wird.

- 04.12.2026 (Postfach): Einkäufe beim Großhandel kommen jetzt als PDF-Rechnung per Mail (Kundenkarte im Online-Konto hinterlegt). Diese Belege sofort mit Netto, USt und Zweck notieren und ablegen. Die USt darauf ist Vorsteuer und senkt die Umsatzsteuer-Zahllast.

## 04.12.2026 – Wochenpflege
- Die letzte Winterdienst-Anfrage über die Website kam von Privatleuten mit Einfamilienhaus, nicht von einer Hausverwaltung. Darum Saison-Band und Flyer auch auf Einfamilienhäuser ausgerichtet.
- Instagram: Liegen noch Inhalte zur Freigabe beim Inhaber, keinen neuen Stapel dazulegen. Sonst stapeln sich Freigaben und es wird gar nichts gepostet.
- 08.12.2026 Postfach: Hausverwaltungen schicken neue Termine (z. B. TÜV/Aufzug) oft als Antwort in einem alten Thread mit altem Betreff. Antworten immer ganz lesen, Termin sofort in den Wochenplan.

## 08.12.2026 – Google-Beitrag + Profilzahlen
- Beitrag 4 (Hausmeisterservice für Hausverwaltungen) veröffentlicht.
- Profil letzte 7 Tage: 19× gesehen, 2 Website-Klicks, 0 Anrufe (Vorwoche: 3× gesehen, 3 Klicks). Einblendungen wieder höher, vor allem in Maps. Erkenntnis: Reichweite schwankt stark von Woche zu Woche; ohne Bewertungen bleibt sie klein. Bewertungen weiter der wichtigste Hebel.

## 11.12.2026 – Wochenpflege
- Website: alle Seiten erreichbar, Saison-Band Winterdienst passt. Keine Änderung nötig.
- Instagram: kein neuer Stapel, weil das Reel „Montage“ noch auf Freigabe wartet (Regel vom 04.12.).
- Kunden-Mails: Inhaber findet „Vielen Dank für Ihre Nachricht“ als Einstieg zu KI-typisch, will es aber trotzdem höflich. Also direkt zur Sache, freundlich, ohne Floskel und ohne zu locker zu werden („gern helfen wir Ihnen wieder …“).
- Google-Profil 7 Tage: 13× gesehen, 0 Klicks, 0 Anrufe. Die Reichweite schwankt weiter stark. Feste Monatspauschalen (z. B. Neubau Düsseldorf) bringen gerade viel mehr als Online-Werbung.
- 13.12.2026: Instagram-Beitrag „Wir suchen Verstärkung in Düsseldorf“ gepostet (Inhaber-OK). Bild öffentlich machen: nach public/img/social/ legen, auf main pushen, warten bis live, dann Windsor create_image_post mit der Website-URL (Windsor-Upload-Host ist im Netzwerk gesperrt). Inhaber wollte: Skyline als Hintergrund, Logo groß vorne, keine Aufgabenliste, Bewerbung per E-Mail.

- 14.12.2026: Fehler: „kannst du Bescheid sagen“ als Sende-Freigabe verstanden und eine Kundenmail direkt geschickt. Inhaber: immer nur Entwürfe. Regel in CLAUDE.md verschärft.
- 15.12.2026: Lieferanten stellen auf E-Rechnung um und verlangen per Mail die Stammdaten mit Frist (sonst Kundenkonto gesperrt). Solche Mails mit Link nie blind anklicken lassen: dem Inhaber raten, sich über die offizielle Seite oder per Anruf beim Händler zu melden.

- 18.12.2026 (Wochenpflege): Website alle 9 Seiten 200, Saison-Band Winter passt. Fotos aus dem Hotel nicht für Social Media nehmen (wirkt wie Bestandskunden-Referenz) – lieber neutrale Außen-/Montagefotos. Grafiken mit eigenem Text (winterdienst-grafik.jpg) eignen sich nicht als Hintergrund für Text-Overlay. Windsor-Gratistarif (1 Konto) blockiert GBP-Zahlen und ggf. Instagram-Posting – Entscheidung des Inhabers abwarten.

## 21.12.2026 – Mängellisten L95 (DE + PL)
- Sprachdiktat des Inhabers: „Klappe“ = Revisionsklappe (Heizung / Wasser-Absperrung), nicht raten. „bei gestrichen“ = beistreichen (ausbessern), nicht „beige“. „Abgas/Abkastung“ = Abkastung (Kofferung) über Küchenschränken.
- Jede Liste: Logo oben, je Punkt Deutsch + darunter Polnisch, eine A4-Seite, unten roter Hinweis „auf komplette Versiegelung achten (Sockel, Türzargen beidseitig)“. Generator im Scratchpad (maengel/gen.py).
- Bei unklaren Stellen lieber kurz nachfragen statt zwei Dinge zusammenzulegen.

## 22.12.2026 – Google-Beitrag
- Beitrag 5 (Feiertage: Abfuhrtermine verschieben sich) veröffentlicht. Posten über Windsor klappt trotz Gratistarif-Sperre, nur das Lesen der Zahlen ist gesperrt (3 Konten verbunden, 1 erlaubt). Keine neuen Profilzahlen.
- 25.12.2026 (Wochenpflege): Social-Grafiken im Nacht-Design der Website bauen (dunkelroter Verlauf, warmes Fensterlicht, Glas-Karte, weißes Logo oben) – der Inhaber wollte den Weihnachtsbeitrag ausdrücklich so. Grafiken mit Text im Hintergrund (z. B. winterdienst-grafik.jpg) taugen nicht als Story-Hintergrund, lieber schlichter Verlauf mit Schnee.

- 29.12.2026: Rechnungsempfänger bei Hausverwaltungen vor jeder Rechnung mit dem Angebot abgleichen. Steht dort der Eigentümer (c/o Verwaltung), muss er auch auf die Rechnung.
- 29.12.2026: Beitrag 6 (Neue Möbel nach Weihnachten) veröffentlicht. Profilzahlen weiter gesperrt (Windsor Gratistarif).
