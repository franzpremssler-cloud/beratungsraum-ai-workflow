# Prompt-Vorlage: Rohdaten zu Praesentationsentwurf

Anders als der Massnahmen-Workflow (eigenes Skript, weil wiederkehrend und
immer gleich strukturiert) ist das hier bewusst ein leichtgewichtiger
Prompt, den man direkt in Claude einfuegt. Der Anwendungsfall ist eher
ad hoc und die Rohdaten sehen jedes Mal anders aus, ein festes Skript
wuerde hier mehr Aufwand kosten als es spart.

## Prompt-Vorlage

```
Du bekommst rohe Projektdaten (Tabelle oder Stichpunkte). Erstelle daraus
einen Foliengliederung fuer eine interne Statuspraesentation.

Format pro Folie:
- Folientitel
- 3 bis 5 Bullet Points, praegnant, keine ganzen Saetze
- Falls sich eine Kernaussage aus den Zahlen ableiten laesst, diese als
  ersten Bullet hervorheben

Rohdaten:
[hier Tabelle oder Stichpunkte einfuegen]
```

## Beispiel

Eingabe (fiktive Zahlen):

```
Projekt Lean-Rollout Bauleitung, Quartalszahlen
- Durchlaufzeit Angebotsfreigabe: von 12 auf 7 Tage gesenkt
- Anzahl Nachtraege pro Monat: von 9 auf 6 gesunken
- Workshop-Teilnahme Bauleitung: 82 Prozent
- Offene Massnahmen aus Vorquartal: 3 von 11 noch offen
```

Beispielhafte Ausgabe von Claude:

```
Folie: Fortschritt Lean-Rollout Bauleitung, Q2

- Durchlaufzeit Angebotsfreigabe fast halbiert (12 auf 7 Tage)
- Nachtraege pro Monat um ein Drittel reduziert (9 auf 6)
- Workshop-Teilnahme der Bauleitung bei 82 Prozent, weiterhin hoch
- 8 von 11 Massnahmen aus dem Vorquartal umgesetzt, 3 noch offen
```

## Warum das im Gespraech ein gutes Beispiel ist

Es zeigt, dass nicht jeder Anwendungsfall ein eigenes Skript braucht.
Die Faehigkeit einzuschaetzen, wann sich Automatisierung lohnt und wann
ein guter, wiederverwendbarer Prompt reicht, ist genau das, was in der
Stellenausschreibung mit "Tools testen und deren Nutzen bewerten"
gemeint ist.
