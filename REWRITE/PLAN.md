# Plán přepisu

Výchozí audit: `REWRITE/baseline.json` a `REWRITE/baseline.csv` (po paragrafech, včetně citací bez karty).

## Pořadí dávek

| # | Kapitola | Rozsah | Důvod pořadí |
|---|---|---|---|
| 0 | Pilot: `12-cast2-hlava5-majetek.md` | § 205–232 | nejčastější agenda; známé chyby (Tpjn 304/2014, 7 Tdo 956/2017, § 8 z. 250/2016) |
| 1 | `08` Život a zdraví | § 140–167 | |
| 2 | `11` Rodina a děti | § 194–204 | chybná citace Tpjn 304/2014 u týrání |
| 3 | `14` Obecně nebezpečné | § 272–292 | drogy, doprava |
| 4 | `13` Hospodářské | § 233–271 | |
| 5 | `17` Pořádek ve věcech veřejných | § 323–368 | korupce |
| 6 | `09`, `10` Svoboda a soukromí; sexuální TČ | § 168–193b | |
| 7 | `15`, `16`, `18`, `19` | zbytek zvláštní části | |
| 8 | `01`–`07` Obecná část | § 1–139 | výklad institutů, jiná struktura sekce C |
| 9 | `20`, `00`, `INDEX`, `README`, `ZASADY`, `VYKLADOVE-OTAZKY`, `DUVODOVA-ZPRAVA` | | přegenerovat podle nového obsahu |

## Akceptační kritéria kapitoly

- audit bez regrese proti baseline;
- u § kapitoly: 100 % znění, F/G/H, cíle judikatury a DZ podle standardu, 0 citací bez karty;
- meta-review vzorku citací bez chyb;
- schválení PR autorem.

## Souběžně

- `komentar-trestni-zakonik` (starší a tenčí verze, 74 slov/§): po dokončení pilotu do README doplnit odkaz na tento repozitář a repozitář archivovat. Rozhodnutí je na autorovi.
- Web open-commentary.com odkazuje na oba repozitáře. Ponechat jen tento.
