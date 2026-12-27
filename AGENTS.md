# Pokyny pro agenty přepisující komentář k TZ

Závazný standard: [REWRITE/STANDARD.md](REWRITE/STANDARD.md). Plán dávek: [REWRITE/PLAN.md](REWRITE/PLAN.md).

## Postup pro jednu dávku (jedna kapitola / hlava)

1. Založ větev `rewrite/<kapitola>` z aktuální `main`.
2. Spusť `python3 tools/audit_komentar.py . --csv /tmp/pred.csv` a zapiš výchozí stav kapitoly.
3. Pro každý paragraf kapitoly:
   1. Doslovné znění z e-Sbírky (`esbirka par 40/2009 "§ N" --k 2026-01-01`) → sekce A. Ověř písmenné přípony (§ 205 ≠ § 205a).
   2. Důvodová zpráva: ST 410/0 (PSP, 5. VO); u novelizovaných ustanovení DZ k novele → sekce D.
   3. Judikatura přes SLV: `search_decisions` s `reg_num=40, reg_year=2009, reg_par=N` (idx `ns` a `us`), vyber podle priority ze standardu, každé rozhodnutí přečti celé (`fetch_decision`, všechny strany), založ kartu → sekce E.
   4. Stávající text oddílu přepiš: zachovej, co je správné, a oprav, co neodpovídá znění nebo judikatuře. Doplň B, C, F, G, H.
4. Spusť audit s `--baseline REWRITE/baseline.json`. Kapitola nesmí zhoršit žádnou metriku a u svých § musí splnit cíle standardu.
5. Commit po paragrafech nebo skupinách (`§ 205–208: přepis podle standardu`), trailer `Co-authored-by: Perplexity <noreply@perplexity.ai>`.
6. Otevři PR do `main`. Do těla dej tabulku metrik před/po a seznam rozhodnutí, která byla z původního textu odstraněna, s důvodem.

## Zákazy

- Nepushovat přímo do `main`. Každá kapitola jde jako PR ke schválení autorem.
- Necitovat rozhodnutí, jehož plný text nebyl přečten. Necitovat z paměti modelu.
- Neměnit licenci, `LICENSE`, `FUNDING.yml` ani autorskou doložku v README.
- Nepřebírat text komerčních komentářů.

## Kontrola po dávce (meta-review)

Jiný agent nebo autor ověří náhodný vzorek 10 % nových citací (nejméně 5) znovu v plném textu. Pokud najde chybu, vrátí se k ověření celá dávka.
