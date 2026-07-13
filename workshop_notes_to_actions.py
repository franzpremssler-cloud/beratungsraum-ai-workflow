"""
workshop_notes_to_actions.py

Wandelt rohe, unstrukturierte Workshop-Notizen automatisiert in eine
strukturierte Massnahmenliste (CSV) um, mit den Spalten:
Massnahme, Verantwortlich, Frist, Prioritaet.

Nutzung:
    python workshop_notes_to_actions.py example_notes.txt output.csv

Voraussetzung:
    - Umgebungsvariable ANTHROPIC_API_KEY gesetzt (siehe .env.example)
    - pip install -r requirements.txt

Ohne gesetzten API-Key laeuft das Skript im DEMO-Modus mit einer
eingebauten Beispielantwort, damit man den Ablauf ohne Kosten testen kann.
"""

import csv
import json
import os
import sys

SYSTEM_PROMPT = """Du bist ein Assistent, der rohe Workshop-Notizen aus \
Beratungsprojekten in eine strukturierte Massnahmenliste umwandelt.

Gib ausschliesslich valides JSON zurueck, als Liste von Objekten mit genau \
diesen Feldern:
- "massnahme": kurze, klare Handlungsbeschreibung
- "verantwortlich": Name oder Rolle, falls in den Notizen erkennbar, sonst "offen"
- "frist": Datum oder Zeitraum, falls erkennbar, sonst "offen"
- "prioritaet": "hoch", "mittel" oder "niedrig", nach Einschaetzung aus dem Kontext

Erfinde keine Informationen, die nicht aus den Notizen hervorgehen oder sich \
plausibel daraus ableiten lassen. Gib nur das JSON zurueck, keinen weiteren Text.
"""

DEMO_RESPONSE = json.dumps([
    {
        "massnahme": "Angebotsvorlage fuer Nachtragsmanagement ueberarbeiten",
        "verantwortlich": "Julia",
        "frist": "naechste Woche",
        "prioritaet": "hoch",
    },
    {
        "massnahme": "Feedback der Bauleitung zum neuen Ablaufplan einholen",
        "verantwortlich": "offen",
        "frist": "vor dem naechsten Jour Fixe",
        "prioritaet": "mittel",
    },
    {
        "massnahme": "Entwurf der Prozesslandkarte an das Kundenteam versenden",
        "verantwortlich": "Franz",
        "frist": "Freitag",
        "prioritaet": "mittel",
    },
    {
        "massnahme": "Ergebnisse aus dem Lean-Workshop im internen Wiki dokumentieren",
        "verantwortlich": "offen",
        "frist": "offen",
        "prioritaet": "niedrig",
    },
])


def call_claude(notes_text: str) -> str:
    """Ruft die Claude API auf und gibt den rohen Antworttext zurueck.

    Faellt auf eine eingebaute Demo-Antwort zurueck, wenn kein API-Key
    gesetzt ist, damit das Skript auch ohne Kosten testbar ist.
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")

    if not api_key:
        print("[Hinweis] Kein ANTHROPIC_API_KEY gefunden, laufe im DEMO-Modus.", file=sys.stderr)
        return DEMO_RESPONSE

    try:
        import anthropic
    except ImportError:
        print("[Fehler] Paket 'anthropic' fehlt. Installiere mit: pip install anthropic", file=sys.stderr)
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": notes_text}],
    )
    return message.content[0].text


def parse_actions(raw_response: str) -> list:
    try:
        return json.loads(raw_response)
    except json.JSONDecodeError:
        start = raw_response.find("[")
        end = raw_response.rfind("]") + 1
        if start != -1 and end != -1:
            return json.loads(raw_response[start:end])
        raise


def write_csv(actions: list, output_path: str) -> None:
    fieldnames = ["massnahme", "verantwortlich", "frist", "prioritaet"]
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for action in actions:
            writer.writerow({key: action.get(key, "") for key in fieldnames})


def main():
    if len(sys.argv) != 3:
        print("Nutzung: python workshop_notes_to_actions.py <notizen.txt> <output.csv>")
        sys.exit(1)

    input_path, output_path = sys.argv[1], sys.argv[2]

    with open(input_path, "r", encoding="utf-8") as f:
        notes_text = f.read()

    raw_response = call_claude(notes_text)
    actions = parse_actions(raw_response)
    write_csv(actions, output_path)

    print(f"Fertig: {len(actions)} Massnahmen extrahiert -> {output_path}")


if __name__ == "__main__":
    main()
