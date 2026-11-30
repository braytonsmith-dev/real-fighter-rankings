# Weekly review proposal, 2026-11-30

Prepared by the scheduled weekly review for Brayton's approval. Nothing here is merged. Weights, rules, thresholds and `config/weights.yaml` are unchanged (frozen v1.0). Merging this branch approves every change below. To reject one, revert that line before merging.

Events covered: none. No UFC event took place between UFC Qatar (Nov 21, already on main through PR #7 and the Nov 24 and Nov 27 rebuilds) and today. `data/raw/ufc_event_details.csv` still ends at Nov 21. Next cards: UFC Fight Night, Dec 5, Riyadh (Adesanya vs. Magomedov), and UFC 335, Dec 12, Las Vegas (Oliveira vs. Lopes).

Build. `PYTHONPATH=src python3 -m mmalab.run_all --quick` ran clean on this branch. It changed no board: `outputs/composite_boards.md` is identical to main, and the only other differences were timestamps and floating-point noise in the last decimal places (including in `outputs/history/board_2026-11-21.csv`). Those generated files were therefore left as on main so the pre-event snapshot for Dec 5 stays exactly as the Monday workflow committed it. This branch carries only the two edited input files and this proposal. `mmalab.checks --ref origin/main` passes; `pytest tests` passes (245 passed, 1 xfailed).

## 1. Proposed changes

| # | File | Change | Why | Source |
|---|---|---|---|---|
| 1 | `data/external/ufc_media.csv` | Appended the current UFC media panel release (176 rows, 11 divisions, champion = rank 0, no interim champions), `as_of` 2026-11-24 | Weekly refresh; the file had been stuck at Oct 31 for two weeks. The fetched page reflects UFC 334 and UFC Qatar (Vallejos #5, Sterling #6, Stirling #2 LHW, Hooker #14 LW). Cross-checked row by row against the 2026-11-24 release already in `data/raw/ufc_rankings_history.csv`: every row matches except three known spelling variants (Patricio Pitbull/Freire, Błachowicz, Cortes Acosta). Ties are kept as the page shows them (Pantoja/Kape 1, Lopes/Evloev 1, Edwards/Peña 2, Sumudaerji/Erceg 12, Figueiredo/McGhee 12). | https://www.ufc.com/rankings |
| 2 | `config/short_notice.yaml` | Chris Gutierrez, 2026-12-12 | Late-added UFC 335 bantamweight bout vs. Cody Haddon, announced about Nov 27, about 15 days notice. Applies only if the bout takes place; revert if it falls through. | https://www.si.com/fannation/mma/news/ufc-335-adds-short-notice-fight-featuring-8-year-ufc-vetera |
| 3 | `config/short_notice.yaml` | Cody Haddon, 2026-12-12 | Same bout. Both fighters get entries, following the Mitchell/Yousaf and Cortes Acosta/Walker precedent for a newly added bout. | Same |

Effect of item 1: none on any board this week. `official_ranks.load_releases` reads `ufc_media.csv` only for dates after the last release in `ufc_rankings_history.csv`, which already holds Nov 24. The refresh keeps the fallback file current for weeks when the history scrape lags.

Not done: `data/external/ufc_meta.csv`. The fetch of ufc.com/rankings was truncated before the Meta section, so only the media panel could be read verbatim. I did not use the tool's summary of the cut-off portion, which contradicted the page in places. Meta stays at Oct 31.

### Checked, nothing to add

- Retirements and releases. Ortega (Nov 21) is already excluded on main. Cody Garbrandt has said his Feb 2027 Cleveland bout will be his last; that is a plan, not a retirement, so no entry. No other retirements or releases found for Nov 22 to 30.
- Injuries and layoffs. No new documented injuries or returns found. Aspinall and Shevchenko entries remain open.
- Titles. None vacated, stripped or newly won. No new interim titles or reserved shots.
- Division moves. None announced.
- Drug-test overturns. None found.
- Short notice, Dec 5. Anvarbek Daniyalbekov vs. Robert Bryczek was reportedly added on about Nov 24 (11 days). The only source is EssentiallySports relaying a Vestnik MMA post on X, so it is not proposed. I will look for UFC confirmation next week; the entry can be added after the event, since it carries the bout date.
- Unmatched names. Roque Conceição and Quentin Pasley (UFC 335) already exist in UFCStats under the same spelling (fighter-details/b4ebc1539a08054b and 15b1f83a90302adf). No alias needed. Older rows in `predictions/unmatched_names.csv` were resolved in earlier reviews.

## 2. Needs Brayton's judgment

1. Julianna Peña. Last bout June 7, 2025; 533 days on the Nov 21 board, where she is Women's Bantamweight #9. She passes 540 days about Nov 29 and will leave the next board (built after Dec 5) unless a documented injury is added. UFC still ranks her #2. I found no documented injury, so I propose nothing.
2. Items 2 and 3 are dated for a future bout. If the bout is cancelled, revert them.
3. The `ufc_meta.csv` refresh still needs a manual pass.
4. Still open from earlier weeks: Petersen and Petroski short-notice entries (aggregator-only sources), Grant Dawson's "OUT" tag, single-source departures (Naimov, Buzukja, Pennington and others).

## 3. Board movements, top 15 (versus main)

None. `outputs/composite_boards.md` from this branch's rebuild is byte-identical to main. No new bouts, and items 2 and 3 take effect only after Dec 12.

## 4. Audit trail items that look wrong or need judgment

Nothing new. `outputs/audit_top30.csv` is unchanged from main. The items flagged last week still stand: Almabayev at Flyweight #3 after a loss, Royval down four places without a bout, Vallejos at Featherweight #1 on a thin resume (score +0.75 against Sterling's +1.45), Medic up three places through calendar aging. Board quality (`outputs/board_quality.json`): the override count rises from 5 to 7 with items 2 and 3; nothing else changes.

## 5. Forward validation (outputs/forward_validation.json, prospective since the Oct 1 freeze)

Unchanged, since no bouts were added.

| Primary population (both scored) | Value |
|---|---|
| Bouts | 62 |
| REAL concordance | 54.8% (95% CI 42.5% to 66.6%) |
| REAL log loss | 0.742 |
| Results-only Elo log loss | 0.730 |
| Performance-adjusted Elo log loss | 0.729 |

| Secondary population | Bouts | REAL concordance |
|---|---|---|
| Both fighters in the top 30 | 31 | 67.7% |
| Both in the top 15 | 17 | 76.5% |
| Title fights | 4 | 4 of 4 |

Where both fighters held an official rank (20 bouts), the official board was concordant in 50.0% and REAL in 70.0%. REAL's log loss is still above both Elo baselines on the primary population. Interim and descriptive only (PREREGISTRATION section 2).

## 6. Picks record (outputs/picks_summary.json)

- Graded 80: 46 correct, 34 incorrect (57.5%, Wilson 95% 46.6% to 67.7%). Log loss 0.689 against 0.693 for a coin flip.
- Same bouts: results-only Elo 50.0%; shadow v1.1 64.1% (log loss 0.679, 78 bouts). Market at lock (48 bouts): 75.0% (0.622) against the model's 62.5% (0.674).
- Pending 22: 14 for Dec 5 (12 picks, 2 no-pick) and 8 for UFC 335 (7 picks, 1 no-pick, locked Nov 27).
- Void 15: the 13 from last week plus the two UFC 334 locks that voided on Nov 24 under the 10-day rule, as expected (Sadykhov vs. Nascimento, cancelled; Yanez vs. Diaz, Yanez withdrew and was replaced by Alatengheili). No-pick 7.
- The schedule feed was unreachable from this run (URLError); the saved copy was used, so no new locks were written. The Gutierrez vs. Haddon bout may not yet be locked; the Monday or Friday workflow run should pick it up inside the 21-day window.
