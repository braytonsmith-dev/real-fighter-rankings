# Weekly review proposal, 2026-12-21

Prepared by the scheduled weekly review for Brayton's approval. Nothing here is merged. Weights, rules, thresholds and `config/weights.yaml` are unchanged (frozen v1.0). Merging this branch approves every change below. To reject one, revert that line before merging.

## 0. Read first: the weekly rebuild has been failing since Dec 15

The `weekly-boards` workflow failed on Dec 15 (run 49518480168) and Dec 18 (run 50355503188) at the step "Run the fast test suite before the rebuild". The cause is the stale test flagged last week (section 2, item 7 of the 2026-12-14 proposal): `tests/test_disambiguation.py` line 217 expects the flyweight Bruno Silva to have exactly 12 bouts, and his Dec 5 bout made it 13. Today's Monday run has not started yet and will fail the same way unless this branch is merged first.

Consequences while it stays broken:

1. UFC 335 (Dec 12) is not on the published boards. Main still shows data through Dec 5.
2. The UFC 335 picks are not graded on main (`outputs/picks_summary.json` there still reads 91 graded).
3. The UFC Dallas card (Jan 16, 2027) enters the 21-day lock window on Dec 26, so the first run that can lock its picks is Monday Dec 28. The pre-event snapshot for Jan 16 also depends on a successful run before that date.

Item 1 below fixes the test. After merging, either run the workflow by hand (Actions, weekly-boards, Run workflow) or let the Friday Dec 25 run pick it up. Merge before Dec 28 to keep the Jan 16 picks on schedule.

Events covered: none new since the last review. UFC 335 (Dec 12, Las Vegas) is still the latest event; the upstream Greco1899 scraper holds it (checked 13:50 UTC today) and martj42's rankings history holds the Dec 15 media release. No UFC event is scheduled until UFC Dallas, Jan 16, 2027.

Build. I ran `PYTHONPATH=src python3 -m mmalab.run_all --quick` twice with the refreshed upstream data (through Dec 12): once on this branch and once on an unmodified copy of main. Both ran clean (`unmatched event dates: 0`). On this branch `mmalab.checks --ref origin/main` passes and `pytest -m "not slow"` gives 249 passed, 1 xfailed, both on the committed Dec 5 data (what the workflow tests first) and on the refreshed Dec 12 data (what the next run will test). As in earlier weeks, this branch carries only the edited inputs, the test fix and this proposal; the bot regenerates outputs and writes the new `board_2026-12-12.csv` snapshot, and the committed Dec 5 snapshots are untouched.

## 1. Proposed changes

### 1A. Test fix (unblocks the workflow)

| # | File | Change | Why |
|---|---|---|---|
| 1 | `tests/test_disambiguation.py` | The two exact bout counts for the Bruno Silvas (`== 11`, `== 12`) become lower bounds (`>= 11`, `>= 12`); the division checks are unchanged. | An active fighter's bout count grows each event, so an exact count fails the rebuild every time he fights. The division sets are what show the two careers are kept apart. This is a test change only: no method, weight or output changes. |

### 1B. Roster exclusions (`config/roster_exclusions.yaml`)

One new departure this week, and 22 older ones that earlier reviews missed. I found the older ones by checking the roster.watch removal log and the ufc.com "Not Fighting" list against the exclusions file, then confirming each with a news report. roster.watch alone was not treated as enough: several fighters it lists as removed (Jessie Rosas, Sedriques Dumas, Gianni Vazquez, Darrius Flowers) have fought since, so they are left alone.

| # | Fighter | Board on main | Since | Why | Source (first listed) |
|---|---|---|---|---|---|
| 2 | Macy Chiasson | Women's Bantamweight #18 | 2026-12-09 | Announced her retirement, reported Dec 9, after the UFC 334 loss to Bia Mesquita | https://www.postwrestling.com/2026/12/09/macy-chiasson-announces-retirement-following-ufc-334-loss/ |
| 3 | Henry Cejudo | Bantamweight #44 | 2025-12-07 | Retired after the UFC 323 loss to Payton Talbott, Dec 6, 2025 (announced as his final fight); later appearances are RAF wrestling, not MMA | https://africa.espn.com/mma/story/_/id/47230304/henry-cejudo-retires-loss-payton-talbott-ufc-323 |
| 4 | Paul Craig | Light Heavyweight #50 | 2025-09-07 | Retired after the UFC Paris loss, Sept 6, 2025 | https://www.si.com/fannation/mma/news/fan-favorite-four-fighters-removed-ufc-roster |
| 5, 6 | Austin Hubbard, Maheshate | Lightweight #92, #93 | 2025-09-12 | Removed from the roster that week (UFC Roster Watch) | same |
| 7 | Mohammed Usman | Heavyweight #46 | 2026-02-12 | Removed after a 30-month anti-doping suspension | https://www.bjpenn.com/mma-news/mohammed-usman/mohammed-usman-brother-kamaru-usman-released/ |
| 8 | Adam Fugitt | Welterweight #69 | 2026-02-12 | Released after the UFC 324 loss | https://www.mmahive.com/?p=1019511 |
| 9, 10 | Erik Silva, Kris Moutinho | Featherweight #81, Bantamweight #79 | 2026-03-11 | Released after UFC 326 and UFC Mexico | https://www.sportbible.com/mma/ufc/dana-white-cuts-release-roster-518135-20260312 |
| 11 | Terrance Saeteurn | Flyweight #40 | 2026-03-26 | Released, same Guilherme Cruz report as Rendon and Lacerda (already excluded) | https://www.essentiallysports.com/ufc-mma-news-dana-white-cuts-three-more-fighters-as-ufc-roster-purge-continues |
| 12 to 14 | Antonio Trocoli, Luana Carolina, Bruna Brasil | Middleweight #74, Women's Flyweight #24, Women's Strawweight #41 | 2026-03-31 | Released, reported by Guilherme Cruz | https://www.essentiallysports.com/ufc-mma-news-ufc-cuts-three-brazilian-fighters-signs-two-new-prospects-after-seattle-card/ |
| 15 | Shem Rock | Lightweight #78 | 2026-04-21 | Released after two UFC losses | https://cagesidepress.com/2026/04/21/pedro-munhoz-shem-rock-ufc-release/ |
| 16 to 18 | Ivan Erslan, Tuco Tokkos, Daniel Barez | Light Heavyweight #41, #37, Flyweight #43 | 2026-05-21 | Removed with Ketlen Vieira (already excluded), reported by Guilherme Cruz | https://heavy.com/sports/ufc/ufc-parts-ways-with-ketlen-vieira/ |
| 19 | Jesus Aguilar | Flyweight #35 | 2026-05-26 | Removed days after withdrawing from UFC Macau | https://heavy.com/sports/ufc/ufc-removes-more-fighters-from-roster/ |
| 20 to 22 | Vince Morales, Jamie Mullarkey, Lando Vannata | Bantamweight #84, Lightweight #82, #89 | 2026-05-29 | Removed in the same update as Daniel Marcos (already excluded) | https://www.si.com/fannation/mma/news/ufc-releases-four-veteran-fighters-combined-46-fights-ufc-experience |
| 23, 24 | Aoriqileng, Bruno Lopes | Bantamweight #77, Light Heavyweight #46 | 2026-09-04, 2026-09-09 | Removed in Sept 2026 (UFC Roster Watch, reported Sept 18; ufc.com lists both as Not Fighting). Dates from roster.watch. | https://www.essentiallysports.com/ufc-mma-news-khabib-nurmagomedov-s-teammate-among-nine-fighters-cut-in-recent-ufc-roster-purge/ |

Luana Carolina (Women's Flyweight #24) is the only one inside a displayed top 30. The backdated entries change only boards built from now on. Committed snapshots are never rewritten, and later roster information does not change earlier eligibility (PREREGISTRATION section 4).

### 1C. Layoff (`config/layoffs.yaml`)

| # | Fighter | Entry | Why | Source |
|---|---|---|---|---|
| 25 | Yair Rodriguez | since 2025-10-22, until null | Hand surgery reported Oct 22, 2025 (injury dated to right after the Apr 12, 2025 loss to Pitbull); injured again and withdrew from the Sept 12, 2026 Noche UFC main event; booked against Steve Garcia at featherweight, UFC Dallas, Jan 16, 2027. That is 644 days, inside the 730-day injury limit. Without the entry he aged off the board at 540 days (Oct 4, 2026). Set `until` to 2027-01-16 once he fights. | https://www.si.com/fannation/mma/news/ufc-champion-yair-rodriguez-significant-layoff-hand-surgery ; https://heavy.com/sports/ufc/yair-rodriguez-explains-noche-ufc-withdrawal/ ; https://sports.yahoo.com/mma/articles/yair-rodriguez-details-rough-21-212019205.html ; booking: https://mmasucka.com/news/ufc-dallas-main-event-set-between-yair-rodriguez-steve-garcia/ |

He enters at Featherweight #5 (section 2, item 1). I checked every other fighter booked from Jan 16 to Feb 13 against the 540-day limit. Only Yair was off the board for inactivity.

### 1D. Official and Meta rankings

| # | File | Change | Check |
|---|---|---|---|
| 26 | `data/external/ufc_media.csv` | Appended the media-panel release after UFC 335, `as_of` 2026-12-15 (176 rows, champion = rank 0, no interim champions) | Matches martj42's 2026-12-15 release row by row except the three known spelling variants (Patricio Pitbull/Freire, Błachowicz, Cortes Acosta). Ties kept as shown (Figueiredo/McGhee 12). Diego Lopes is listed at both Featherweight #2 and Lightweight #4, as on ufc.com. |
| 27 | `data/external/ufc_meta.csv` | Appended the Meta release "Last updated: Saturday, Dec. 12", `as_of` 2026-12-12 (176 rows) | 24 rows differ from Dec 5, all in divisions with UFC 335 results (Moreno, Pereira, Lopes into Lightweight, Montague, Cavalcanti). No second source exists for Meta, and it is used for comparison only, never as a score input. Meta still lists Macy Chiasson (retired, item 2) at Women's Bantamweight #15. |

Effect of items 26 and 27 on scores: none. No bouts have taken place after these releases.

### Checked, nothing to add

- Titles. No title changed hands on Dec 12. Gaethje still holds the lightweight title; the talk of stripping him is opinion, with no UFC decision. Prates vs. Morales (interim welterweight, UFC 336, Jan 30) is unchanged. Aspinall's and Shevchenko's reserved spots and layoffs stay open.
- Retirements. Kayla Harrison has hinted at retirement but has not announced it. Amanda Nunes has said she will fight again, so her absence from the Meta board is Meta's choice, not a retirement.
- Injuries. Tsarukyan's surgery (reported Dec 11) has no layoff consequence: he fought 78 days before Dec 12. Aljamain Sterling's groin injury happened at a RAF wrestling event, and his timeline is unknown. I found no other long injury.
- Short notice. No UFC bouts since Dec 12, so no new entries. Daniyalbekov (Dec 5) is still sourced only by AgentMMA (section 2, item 4).
- Division moves. None announced. Prochazka has mentioned three possible weight classes, but nothing is booked.
- Drug-test overturns. None new. The Idiris case is still open (section 2, item 3). Iasmin Lucindo's 2026 suspension came from an out-of-competition sample and overturned no result.
- Unmatched names. No new rows in `predictions/unmatched_names.csv` since Dec 8.

## 2. Needs Brayton's judgment

1. Yair Rodriguez (item 25) is the most consequential change. He returns at Featherweight #5 (score order #4, then placed #5 by the head-to-head rule) with 610 days since his last bout, and he headlines the next card. The injury is documented by contemporary reports (Oct 2025 surgery, Aug 2026 withdrawal), so the entry fits the v1.0 injury rule. Two cautions. His own account of the full layoff came only on Dec 2, 2026. And the entry puts both fighters of the Jan 16 main event on the pre-event snapshot, so that bout will count in the forward test. Revert item 25 if you would rather he re-enter after he fights.
2. The size of the missed-release backlog (items 3 to 24). Earlier reviews checked news for new departures but did not reconcile against the full roster log, so 22 departures stayed on the boards for 3 to 15 months. None was in a top 15, and only Luana Carolina was in a top 30; their removal moves top-15 fighters only through the score-scale and head-to-head effects in section 3A. I propose making the roster.watch log and ufc.com "Not Fighting" reconciliation a standing step of this review. Still unresolved: Muhammad Naimov (Featherweight #77; roster.watch and ufc.com show him off the roster, but I found no news report); Dennis Buzukja (Featherweight #91; he announced a voluntary "step back" on Oct 7, not a release); Saygid Izagakhmaev (Welterweight #49; named in one aggregated cut list but missing from roster.watch and the Not Fighting list); Tecia Pennington (Women's Strawweight #15 on main; roster.watch logs a Jan 21 removal, but I found no report and she does not appear on the Not Fighting list). None is proposed.
3. Still open from earlier weeks: Alibi Idiris's overturned win over Ode Osbourne (needs a data-correction file or an upstream fix); the Andrusca vs. Osmanli pick, which voided on Dec 16 under the 10-day rule as predicted; the Petersen and Petroski short-notice entries; Grant Dawson's "OUT" tag. `picks_summary.json` again reports `feed_status.ok: true` although the ESPN host was unreachable (blocked from this environment; the saved copy was used).
4. Daniyalbekov short-notice entry (Dec 5): one source only. Not proposed.
5. The workflow runs the test suite against committed data before refreshing it. That ordering is sensible, but any test tied to a live count will break again. Worth a look for other hard-coded counts. I found none in the fast suite.

## 3. Board movements, top 15

### 3A. Effect of this branch (both builds on the Dec 12 data: unmodified main versus this branch)

| Division | Fighter | Main -> branch | Why |
|---|---|---|---|
| Featherweight | Yair Rodriguez | off -> 5 | Item 25 |
| | Jean Silva, Steve Garcia, Lerone Murphy, Arnold Allen, Youssef Zalal, Pat Sabatini, Joanderson Brito, Mairon Santos, Luke Riley, Tommy McMillen | each down one (5 through 14 -> 6 through 15) | |
| | Melquizael Costa | 15 -> 16 | |
| Bantamweight | Montel Jackson | 11 -> 9 | Score order #10 -> #9 once Cejudo, Moutinho, Morales and Aoriqileng leave the division's scale |
| | Raoni Barcelos | 10 -> 16 | Head-to-head lift over Jackson lost: the gap becomes 7 places, above the recent-win allowance of 6 (`max_gap_recent`). Correct under v1.0, but it shows how sensitive the sequential rule is to small score shifts. |
| | Rosas Jr. 9 -> 10, Martinez 12 -> 11, Haddon 13 -> 12, Hiestand 14 -> 13, Elijah Smith 15 -> 14, Zahabi 16 -> 15 | | |
| Flyweight | Imanol Rodriguez 10 -> 9, Kai Kara-France 9 -> 10, Jafel Filho 16 -> 14, Ramazan Temirov 14 -> 16 | | Near-ties reordered once Aguilar, Barez and Saeteurn leave |
| Women's Strawweight | Loopy Godinez 7 -> 6, Fatima Kline 6 -> 7 | | Near-tie (scores 0.431 vs 0.430) reordered once Bruna Brasil leaves |
| | Tabatha Ricci 16 -> 14, Yan Xiaonan 17 -> 15, Angela Hill 14 -> 16, Shanelle Dyer 15 -> 17 | | Same scale shift; Hill keeps her head-to-head place above Dyer |

No other division changes in its top 15. Macy Chiasson (Women's Bantamweight #18) and Luana Carolina (Women's Flyweight #24) leave without moving anyone into or out of a top 15.

### 3B. What the next rebuild will show versus the board now published (committed main, Dec 5 data)

These come from UFC 335 and the 2026-12-14 changes you already merged, and they happen with or without this branch.

| Division | Moves |
|---|---|
| Heavyweight | Alex Pereira 4 -> 1; Volkov 1 -> 2; Pavlovich 2 -> 3; Hokit 5 -> 4; Blaydes 6 -> 5; Johnny Walker 3 -> 6 |
| Lightweight | Topuria 3 -> 1; Tsarukyan 4 -> 2; Pimblett 5 -> 3; Oliveira 1 -> 4; Holloway 2 -> 5; King Green 11 -> 19 (21 without this branch) |
| Flyweight | Brandon Moreno 6 -> 2; Horiguchi 2 -> 3; Almabayev 3 -> 6 |
| Middleweight | Damian Pinas 16 -> 12 |
| Bantamweight | Cody Haddon 20 -> 12 |
| Women's Strawweight | Jandiroba removed (merged last week); Lucindo 5 -> 3; Angela Hill 26 -> 16 |
| Women's Bantamweight | Dumont removed (merged last week); Michelle Montague 11 -> 6; Ailin Perez 3 -> 2; Edwards 2 -> 3 |
| Women's Flyweight | Maverick 11 -> 10 (layoff merged last week) |
| Light Heavyweight | Yakhyaev 9 -> 8, Rountree 8 -> 9 |

## 4. Audit trail items that look wrong or need judgment (`outputs/audit_top30.csv`, this branch's build)

- Title-cycle placements far from score order are still the board's most visible face-validity cost: Max Holloway (Lightweight score #1, placed #5), Ian Machado Garry (Welterweight #1 -> #4), Merab Dvalishvili (Bantamweight #1 -> #4), Amanda Nunes (Women's Bantamweight #1 -> #4). All are correct under v1.0's sequential rules.
- Kevin Vallejos is now Featherweight #1 from score order #5 (head-to-head), ahead of Sterling, Lopes, Evloev and Yair. Alexa Grasso is Women's Flyweight #1 from score order #4.
- Moves of more than three places without a bout: 4 on the branch (Barcelos 10 -> 16, Melquizael Costa 20 -> 16, Ribovics 22 -> 18, JunYong Park 31 -> 26) against 2 on main with the same data. Barcelos's is caused by this branch (section 3A).
- Board quality, branch versus main on the same data: top-15 turnover 8 new holders (main 6); head-to-head conflicts 128, 39 within the top 15 (main 135 and 38); band outliers 1 (main 5); recent overrides 9 (main 8, the extra being Chiasson).

## 5. Forward validation (`outputs/forward_validation.json`, prospective since the Oct 1 freeze)

Identical on this branch and on main with the Dec 12 data, since UFC 335 is graded against the committed Dec 5 snapshot. Main as published still shows 70 bouts because the rebuild has not run.

| Primary population (both scored) | Value |
|---|---|
| Bouts | 76 |
| REAL concordance | 57.9% (95% CI 46.7% to 68.4%) |
| REAL log loss | 0.716 |
| Results-only Elo log loss | 0.719 |
| Performance-adjusted Elo log loss | 0.729 |

| Secondary population | Bouts | REAL concordance |
|---|---|---|
| Both in the top 30 | 39 | 66.7% |
| Both in the top 15 | 20 | 70.0% |
| Title fights | 4 | 4 of 4 |

Where both fighters held an official rank (24 bouts), the official board was concordant in 50.0% and REAL in 66.7%. Interim and descriptive only (PREREGISTRATION section 2).

## 6. Picks record (`outputs/picks_summary.json`, from the Dec 12 build; main will match once the workflow runs)

- Graded 102: 58 correct, 44 incorrect (56.9%, Wilson 95% 47.2% to 66.1%). Log loss 0.688 against 0.693 for a coin flip. UFC 335: 5 of 11, plus 1 no-pick (Phillips vs. Ewing).
- On the same bouts: results-only Elo 50.0% (log loss 0.699); REAL board 50.8% (65 bouts, 0.752); shadow v1.1 65.7% (99 bouts, 0.672); market at lock 69.7% (66 bouts, 0.656) against the model's 59.1% on those bouts.
- Pending 1: Pinas vs. Susurkaev (Dec 12). Susurkaev withdrew with a broken foot and Pinas fought Ewert instead (that bout was locked separately and graded correct), so this pick voids on Dec 22 under the 10-day rule.
- Void 19 (4 new): Adesanya vs. Shara Magomedov (Magomedov withdrew), Spivac vs. Pinto (cancelled), Andrusca vs. Osmanli (name mismatch, section 2, item 3), Hooper vs. Padilla (no contest, accidental low blow). No-pick 10.
- Next locks: UFC Dallas (Jan 16) from the Dec 28 run, if the workflow is fixed by then (section 0).

Sources: every URL in the tables above; https://www.ufc.com/rankings for the official and Meta boards; https://roster.watch/log.html and https://www.ufcalendar.com/blog/who-left-the-ufc-roster-2026 for the roster reconciliation; https://heavy.com/sports/ufc/ufc-dallas-gets-6-new-fights/ and https://sports.yahoo.com/articles/ufc-confirms-six-event-schedule-181315013.html for the Jan and Feb 2027 bookings; https://boxingnews.com/news/nunes-confirms-return-ufc-334-loss for Nunes; https://bloodyelbow.com/2026/12/11/arman-tsarukyan-reveals-he-recently-underwent-career-changing-surgery-as-he-sets-long-term-ufc-goal/ for Tsarukyan; https://www.yardbarker.com/mma/articles/ex_ufc_champion_issues_statement_after_groin_injury_that_cost_him_a_bout/s1_17730_44741165 for Sterling; https://mmasucka.com/news/dennis-buzukja-announces-ufc-break-im-stepping-back-from-the-ufc-for-the-time-being/ for Buzukja.
