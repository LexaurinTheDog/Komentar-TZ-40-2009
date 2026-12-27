# Cílový standard komentáře k TZ (podle Komentar-OZ-89-2012)

Měřítkem kvality je [Komentar-OZ-89-2012](https://github.com/LexaurinTheDog/Komentar-OZ-89-2012), nejpropracovanější komentář v sadě Open Commentary. Tento standard převádí jeho strukturu na trestní zákoník a zároveň odstraňuje slabiny, které se v OZ objevily.

## Výchozí stav a cíl (audit `tools/audit_komentar.py`, 27. 12. 2026)

| Metrika (podíl oddílů §) | OZ 89/2012 | TZ 40/2009 dnes | Cíl TZ |
|---|---|---|---|
| doslovné znění zákona | 97 % | 1 % | 100 % |
| pasáž důvodové zprávy | 96 % | 0 % | ≥ 90 % (jinak výslovná poznámka „DZ k ustanovení mlčí“) |
| alespoň 1 ověřené rozhodnutí | 73 % | 16 % | ≥ 75 % ve zvláštní části, ≥ 60 % v obecné části |
| sekce F / G / H | 96 % | 89 % | 100 % (mimo zrušená ustanovení) |
| medián slov na oddíl | 1 211 | 671 | ≥ 900 u ustanovení se skutkovou podstatou |
| karet judikatury | 1 941 | 23 | každé citované rozhodnutí má kartu |
| citací bez karty | 159 | 93 | 0 |

## Struktura oddílu jednoho paragrafu

```
### § 205 — Krádež

#### A. Znění
> doslovné a úplné znění všech odstavců a písmen, bez parafrází a zkracování
> (zdroj: e-Sbírka, znění účinné od 1. 1. 2026; odkaz s kotvou #par_205)

#### B. Účel a chráněný zájem
#### C. Výklad znaků
Objekt – objektivní stránka (jednání, následek, příčinná souvislost) – subjekt – subjektivní stránka;
kvalifikované skutkové podstaty; příprava/pokus; jednočinný souběh a vztah k jiným TČ;
hranice vůči přestupku (zákon č. 251/2016 Sb.) a zásada subsidiarity (§ 12 odst. 2).
U obecné části se znaky nahrazují výkladem institutu (podmínky, účinky, procesní dopad).

#### D. Vazby a vývoj
- související § TZ, TŘ, ZSVM, TOPO, přestupkového práva;
- 📎 doslovné znění cizího ustanovení jen tehdy, když na něm výklad stojí;
- **Důvodová zpráva** (sněmovní tisk 410/0, PSP 5. VO, 2008): doslovná pasáž k ustanovení;
  u ustanovení vložených nebo změněných novelou pasáž DZ k té novele;
- novely ustanovení s datem účinnosti (e-Sbírka `zneni` / `diff`).

#### E. Judikatura
- *NS* [8 Tdo 375/2018](odkaz) (ECLI:CZ:NS:2018:8.TDO.375.2018.1), usnesení ze dne 11. 4. 2018 —
  věcná teze vlastními slovy, k čemu se rozhodnutí vztahuje
  > doslovná nosná pasáž z odůvodnění (nikoli záhlaví ani metadata)
  → karta: [judikatura/NS/NS-8-Tdo-375-2018.md](...)

#### F. Kazuistika
1. Modelová situace – 2. Právní otázka – 3. Použitelné právo – 4. Subsumpce – 5. Řešení – 6. Varianty

#### G. Protiargumenty a rizika
Nejméně 2 protiargumenty s neutralizací (obhajoba / obžaloba) a slabé místo; procesní pasti.

#### H. Praktický závěr
Shrnutí + checklist pro obhájce, státního zástupce, soud a poškozeného.
```

## Pravidla pro judikaturu (přísnější než v OZ)

1. **Když nevíš, nepiš nic.** Rozhodnutí se cituje, jen pokud bylo nalezeno a **přečteno v plném textu** (SLV `fetch_decision`, všechny strany, nebo úřední web soudu).
2. Každá citace musí obsahovat soud, sp. zn., ECLI, druh a datum rozhodnutí a ověřený odkaz. U publikovaných rozhodnutí se uvádí i číslo ve Sbírce (např. „č. 51/2015 Sb. rozh. tr.“).
3. Teze musí odpovídat tomu, co rozhodnutí skutečně řeší **k danému ustanovení**. Shoda spisové značky nestačí: Tpjn 304/2014 existuje, ale týká se úřední osoby (§ 127), ne krádeže ani týrání.
4. Doslovná pasáž se bere z odůvodnění. Nikdy necitovat záhlaví, hesla nebo metadata (v OZ se to stávalo: „2023 Spisová značka : 33 Cdo …“).
5. Pořadí priority: stanoviska trestního kolegia (Tpjn) → rozhodnutí ve Sbírce (R) → nálezy ÚS → ESLP/SDEU → neuveřejněná usnesení NS (jen jako doplněk).
6. Každé rozhodnutí má kartu v `judikatura/<SOUD>/<SOUD>-<sp-zn>.md` (vzor níže) se seznamem míst, kde je citováno.
7. Nepřebírat rozhodnutí z původního textu bez nového ověření. Všech 111 stávajících sp. zn. se považuje za neověřené.

### Vzor karty

```
# NS 8 Tdo 375/2018
| | |
|---|---|
| Soud | Nejvyšší soud |
| Spisová značka | 8 Tdo 375/2018 |
| ECLI | ECLI:CZ:NS:2018:8.TDO.375.2018.1 |
| Druh a datum | usnesení ze dne 11. 4. 2018 |
| Publikace | – / č. …/… Sb. rozh. tr. |
| Plný text | odkaz na rozhodnuti.nsoud.cz / SLV |
| Ověřeno | 2026-12-27, plný text přečten (SLV) |

## Právní věta / nosná teze
## Citované pasáže (doslovně z odůvodnění)
## Citováno v komentáři
```

## Pravidla pro znění a prameny

- Znění zákona jen z e-Sbírky (skill `esbirka`, `par 40/2009 "§ N" --k 2026-01-01`). Před začátkem dávky zkontrolovat `zneni 40/2009` na budoucí znění a uvést je v D.
- Odkazy na přestupky: zákon č. 251/2016 Sb. (skutkové podstaty), zákon č. 250/2016 Sb. (obecná část). Tyto zákony nezaměňovat.
- Definiční ustanovení (§ 110–139) citovat doslovně při prvním použití v oddílu (např. § 121 vloupání, § 134 věc, § 138 hranice škody).
- Literaturu (komentáře C. H. Beck, Wolters Kluwer) uvádět jen s přesnou citací (autor, dílo, vydání, strana); bez doslovného přebírání.
