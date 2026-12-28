# Weekly review proposal, 2026-12-28

Prepared by the scheduled weekly review for Brayton's approval. Nothing here is merged. Weights, rules, thresholds and `config/weights.yaml` are unchanged (frozen v1.0). Merging this branch approves the one change below; to reject it, close the branch without merging.

Events covered: none new since the last review. UFC 335 (Dec 12, Las Vegas) is still the latest event in `data/raw/ufc_event_details.csv` and in the upstream Greco1899 scraper (checked today). The next card is UFC Dallas, Jan 16, 2027 (Rodriguez vs. Garcia).

Workflow status: the fix merged last week worked. `weekly-boards` succeeded on Dec 21 and Dec 25, and main now shows data through Dec 12. Today's Monday run had not started at 13:55 UTC. It is the first run that can lock the UFC Dallas picks (Jan 16 enters the 21-day window on Dec 26; the saved ESPN copy from Dec 25 covers Dec 25 to Jan 15 only, so it holds no events).

Build. I ran `PYTHONPATH=src python3 -m mmalab.run_all --quick` twice on the committed Dec 12 data: once on unmodified main and once on this branch. Both ran clean. The main build reproduces the published boards exactly. On this branch `mmalab.checks --ref origin/main` passes ("all checks passed") and `pytest -m "not slow"` gives 253 passed, 1 xfailed. As in earlier weeks, the branch carries only the edited input and this proposal; the bot regenerates outputs on its next run.

## 1. Proposed change

| # | File | Entry | Why | Sources |
|---|---|---|---|---|
| 1 | `config/division_overrides.yaml` | Diego Lopes, Lightweight, since 2026-12-13, until null | Announced the move to 155 on Aug 13, 2026 after two featherweight title losses to Volkanovski. Knocked out Charles Oliveira at lightweight at UFC 335 (Dec 12). After the fight: "Now, my idea is I keep 155" (Sherdog, Dec 13). His manager Jason House, Dec 27: he stays at lightweight "I would think so for now." No next bout is booked. The three-year rule keeps him at Featherweight because only one of his recent bouts is at 155. | https://www.sherdog.com/news/news/Diego-Lopes-leans-toward-staying-at-lightweight-after-Charles-Oliveira-KO-203985 ; https://www.essentiallysports.com/ufc-mma-news-diego-lopes-manager-issues-statement-on-potential-justin-gaethje-fight-and-the-bmf-champs-lw-future/ ; https://heavy.com/sports/ufc/diego-lopes-confirms-weight-class-change/ |

The since date is the first board that holds the UFC 335 bout. The committed Dec 12 snapshot is not rewritten (PREREGISTRATION section 4).

### Checked, nothing to add

1. Retirements and releases. None this week. The roster.watch log shows only additions since Dec 14 (Jorge Masvidal and Damian Piwowarczyk, Dec 22). Brian Ortega's Nov 21 retirement is already excluded. Still unresolved from last week, no new reports: Naimov, Buzukja, Izagakhmaev, Tecia Pennington.
2. Injuries and layoffs. Gilbert Urbina withdrew from UFC Dallas (torn deltoid, low-grade elbow tear, posted Dec 25; https://middleeasy.com/mma-news/gilbert-urbina-ufc-dallas-withdrawal-training-injuries/). His last bout was Aug 1, 2026, so he is far from the 540-day limit; no entry needed. Conor McGregor's knee rehab update (Dec 27) changes nothing: his last bout was July 11, 2026. Yair Rodriguez's layoff stays open until he fights on Jan 16. Aspinall, Shevchenko and Maverick are unchanged.
3. Titles. No title changed hands. Talk of Sean Strickland vacating is commentary; he is booked to defend against Imavov at UFC 337 (Feb 20). Prates vs. Morales (interim welterweight) remains the UFC 336 co-main on Jan 30, behind Van vs. Kape for the flyweight title. No interim, vacant or reserved change.
4. Division moves. Lopes only (item 1). Michael Morales and Carlos Prates talk about future moves; nothing is booked.
5. Short notice. No bouts took place, so no entries. The Jan 23 additions (Blaydes vs. Fortune, Sabatini vs. Vinicius Oliveira, Magny vs. Donchenko) were announced Dec 26, 28 days out, which is over the 3-week line. A replacement for Robert Valentin at UFC Dallas would qualify; none is named yet.
6. Drug-test overturns. None new. Manon Fiorot's 3-month suspension (in-competition sample, Sept 12, 2026) left her result as a loss, so nothing changes. The Krause and Molina fight-fixing indictments involve former fighters and have overturned no UFC result.
7. Unmatched names. No new rows in `predictions/unmatched_names.csv` since Dec 8. I checked the 12 UFC Dallas names I could confirm against the UFCStats bout names; all match, so no alias is needed.

### Rankings refresh (step 3): no new release

No media-panel or Meta release has been published since the files were last updated. The latest media release in `data/external/ufc_media.csv` is Dec 15 and the latest Meta release in `data/external/ufc_meta.csv` is Dec 12. martj42's history also ends at Dec 15. Nothing was appended.

One discrepancy for your judgment. The ufc.com page I read (stored copy of Dec 27) shows the main lightweight order as Lopes #3 (NR), Oliveira #4 ("rank decreased by 1"). The Dec 15 release in our file, martj42's history and Wikipedia's Dec 15 table all show Oliveira #3, Lopes #4. Every other division matched. Three sources agree with the file, so I left it alone. Neither fighter has a bout before the next release, so the discrepancy changes no score.

## 2. Needs Brayton's judgment

1. Item 1 changes the lightweight top of the board a lot. With the override, Lopes is placed at Lightweight #1 (score order #5, then the v1.0 sequential head-to-head rule lifts him over Oliveira, whom he knocked out, and the title-cycle caps push Topuria and Tsarukyan down). His score (+0.89) is the lowest of the top five. The shadow v1.1 solver places him #2, behind Topuria. The official board has him #4 and Meta #4. The placement is mechanically correct under frozen v1.0, but it is the kind of face-validity cost the sequential rules carry. Last week's test was "add a Lightweight override only if he commits to 155". His Dec 13 statement and his manager's Dec 27 statement are a clear lean, not a booked bout. He has also said the featherweight door is still open. If you would rather wait for a booked 155 bout, do not merge.
2. Forward test. With the override, Lopes's next bout counts in the primary population only if it is at lightweight against someone on the lightweight board. If he goes back to 145 for his next bout while the override stands, that bout drops out of the primary population. Close the entry with `until` if he does.
3. Still open from earlier weeks: Alibi Idiris's overturned win over Ode Osbourne (needs a data-correction file or an upstream fix); the Andrusca vs. Osmanli pick, which voided although the bout took place on Dec 5 (the pick was locked on Nov 16 with the unmatched ESPN spelling, before the alias was added, and grading does not re-read the alias); the Petersen and Petroski short-notice entries; Grant Dawson's "OUT" tag; the Daniyalbekov short-notice entry (one source). `picks_summary.json` again reports `feed_status.ok: true` while the ESPN host was unreachable from this environment (the saved copy was used).

## 3. Board movements, top 15 (both builds on the Dec 12 data: unmodified main versus this branch)

| Division | Fighter | Main -> branch | Why |
|---|---|---|---|
| Lightweight | Diego Lopes | off (Featherweight #3) -> 1 | Item 1; score order #5, head-to-head over Oliveira |
| | Ilia Topuria | 1 -> 2 | |
| | Arman Tsarukyan | 2 -> 3 | |
| | Paddy Pimblett | 3 -> 6 | |
| | Charles Oliveira, Max Holloway | 4, 5 unchanged | |
| | Salkilld 6 -> 7, Saint Denis 7 -> 8, Dawson 8 -> 9, Gamrot 9 -> 10, Padilla 10 -> 11, Nolan 11 -> 12, Ruffy 12 -> 14, Fiziev 13 -> 15 | | Lopes enters above them |
| | Jalin Turner | 14 -> 13 | Score shift within the division |
| | Renato Moicano | 15 -> 16 | |
| Featherweight | Yair Rodriguez | 5 -> 3 | Lopes leaves; Yair's head-to-head and title-cycle trail now lands at 3. He headlines Jan 16 against Steve Garcia (6 on the branch). |
| | Jean Silva, Steve Garcia, Lerone Murphy, Arnold Allen, Youssef Zalal, Pat Sabatini, Joanderson Brito, Mairon Santos, Luke Riley, Tommy McMillen | each up one (6 through 15 -> 5 through 14) | |
| | Melquizael Costa | 16 -> 15 | |

No other division changes. Board quality, branch versus main on the same data: top-15 new holders 9 (main 8); moves of more than three places without a bout 3 (main 4); head-to-head conflicts within the top 15 38 (main 39); band outliers 0 (main 1); recent overrides 10 (main 9, the extra being item 1).

## 4. Audit trail items that look wrong or need judgment (`outputs/audit_top30.csv`, this branch)

Placements three or more places from score order in a top 10:

| Division | Fighter | Final | Trail |
|---|---|---|---|
| Lightweight | Diego Lopes | 1 | score order #5; head-to-head -> #1 (new, item 1) |
| Lightweight | Max Holloway | 5 | score order #1; head-to-head -> #3; title cycle -> #5 |
| Featherweight | Kevin Vallejos | 1 | score order #4; head-to-head -> #1 |
| Women's Flyweight | Alexa Grasso | 1 | score order #4; head-to-head -> #1 |
| Bantamweight | Merab Dvalishvili | 4 | score order #1; title cycle -> #4 |
| Welterweight | Ian Machado Garry | 4 | score order #1; title cycle -> #4 |
| Women's Bantamweight | Amanda Nunes | 4 | score order #1; title cycle -> #4 |

All are correct under v1.0's sequential rules. Three of the seven are a lower-scored fighter placed #1 by a single head-to-head lift; that pattern is the clearest case for the v1.1 solver, which is under its own pre-registered test.

## 5. Forward validation (`outputs/forward_validation.json`, prospective since the Oct 1 freeze)

Identical on this branch and on main; no bouts since Dec 12. Interim and descriptive only (PREREGISTRATION section 2).

| Population | Bouts | REAL concordance (95% CI) | REAL log loss | Results-only Elo log loss | Perf.-adjusted Elo log loss |
|---|---|---|---|---|---|
| Primary (both scored) | 76 | 57.9% (46.7% to 68.4%) | 0.716 | 0.719 | 0.729 |
| Both in the top 30 | 39 | 66.7% (51.0% to 79.4%) | 0.666 | 0.678 | 0.690 |
| Both in the top 15 | 20 | 70.0% (48.1% to 85.5%) | 0.668 | 0.649 | 0.666 |
| Title fights | 4 | 4 of 4 | 0.510 | 0.582 | 0.603 |

Where both fighters held an official rank (24 primary bouts), the official board was concordant in 50.0% and REAL in 66.7%.

## 6. Picks record (`outputs/picks_summary.json`)

1. Graded 102: 58 correct, 44 incorrect (56.9%, Wilson 95% 47.2% to 66.1%). Log loss 0.688 against 0.693 for a coin flip. Pending 0. No-pick 10.
2. Same bouts: results-only Elo 50.0% (log loss 0.699); REAL board 50.8% (65 bouts, 0.752); shadow v1.1 65.7% (99 bouts, 0.672); market at lock 69.7% (66 bouts, 0.656) against the model's 59.1% on those bouts.
3. Void 20 (1 new): Pinas vs. Susurkaev (Dec 12) voided on Dec 22 under the 10-day rule, as expected. Susurkaev withdrew with a broken foot; Pinas fought Chris Ewert instead, which was locked and graded separately. The other voids are unchanged, including Andrusca vs. Osmanli (section 2, item 3).
4. Next locks: UFC Dallas (Jan 16) from today's Monday run.

Sources: every URL in the tables above; https://www.ufc.com/rankings and https://en.wikipedia.org/wiki/UFC_rankings for the rankings check; https://roster.watch/log.html for the roster log; https://www.mmanews.com/article/mma-news-today-december-27-2026 for the Jan 23 bookings, Urbina and Strickland; https://www.ufcalendar.com/events/ufc-336-2027-01-30 for UFC 336; https://heavy.com/sports/ufc/manon-fiorot-suspended-failed-drug-test/ for Fiorot; https://cagesidepress.com/2026/12/11/ufc-responds-to-james-krause-fight-fixing-indictments/ for the indictments; https://boxingnews.com/event/ufc-fight-night-rodriguez-vs-garcia-2027-01-16 for the UFC Dallas card.
