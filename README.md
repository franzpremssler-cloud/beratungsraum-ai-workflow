# Workshop-Notizen zu Massnahmenliste

Kleiner KI-gestuetzter Workflow, der rohe, unstrukturierte Workshop-Notizen
aus Beratungsprojekten automatisiert in eine strukturierte Massnahmenliste
(CSV mit Verantwortlichkeit, Frist und Prioritaet) umwandelt.

## Hintergrund

Nach Workshops liegen Notizen oft als Fliesstext oder Stichpunkte vor.
Das manuelle Heraussuchen und Strukturieren der eigentlichen Massnahmen
kostet Zeit und ist fehleranfaellig. Dieser Workflow nimmt der beratenden
Person diesen Schritt ab und liefert direkt eine sortierbare Liste.

## Nutzung

1. Abhaengigkeiten installieren:
   ```
   pip install -r requirements.txt
   ```
2. API-Key hinterlegen (siehe `.env.example`, echten Key in `.env`
   speichern, `.env` wird von Git ignoriert):
   ```
   export ANTHROPIC_API_KEY=dein-echter-key
   ```
3. Workflow ausfuehren:
   ```
   python workshop_notes_to_actions.py example_notes.txt output.csv
   ```

Ohne gesetzten `ANTHROPIC_API_KEY` laeuft das Skript automatisch im
Demo-Modus mit einer eingebauten Beispielantwort, damit sich der Ablauf
auch ohne aktiven API-Zugriff nachvollziehen laesst.

## Wichtiger Hinweis

`example_notes.txt` enthaelt ausschliesslich frei erfundene Beispieldaten.
Echte Kundendaten aus Beratungsprojekten duerfen ohne ausdrueckliche
Freigabe nicht in externe KI-Tools eingegeben werden.

## Moegliche Erweiterungen

- Export nach Excel statt CSV (z.B. mit `openpyxl`)
- Automatischer Abgleich mit Massnahmen aus vorherigen Workshops
- Anbindung an ein Projekttool (z.B. automatisches Anlegen von Tickets)
