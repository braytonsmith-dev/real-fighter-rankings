# Weekly review proposal, 2026-12-14

Prepared by the scheduled weekly review for Brayton's approval. Nothing here is merged. Weights, rules, thresholds and `config/weights.yaml` are unchanged (frozen v1.0). Merging this branch approves every change below. To reject one, revert that line before merging.

This branch supersedes `weekly-review/2026-12-07`, which was never merged. It carries that branch's input edits unchanged (section 1A) plus this week's (section 1B), so merging this branch alone is enough; the 2026-12-07 branch can then be deleted.

Events covered: UFC Fight Night, Dec 5, Riyadh (Adesanya vs. Kopylov), which reached main through the Dec 12 rebuild, and UFC 335, Dec 12, Las Vegas (Oliveira vs. Lopes), which is not on main yet. The upstream Greco1899 scraper already holds UFC 335 (checked 14:00 UTC today), so the next `weekly-boards` run will ingest it. No UFC event is scheduled until Jan 16, 2027 (Dallas).

Build. `PYTHONPATH=src python3 -m mmalab.run_all --quick` ran clean on this branch (data through Dec 5). `mmalab.checks --ref origin/main` passes. `pytest tests`: 244 passed, 1 failed, 1 xfailed. The failure is not caused by this branch: `test_disambiguation.py` expects the flyweight Bruno Silva to have 12 bouts, and his Dec 5 loss to Jafel Filho makes it 13. It fails the same way on main (section 2, item 7).

As last week, this branch carries only the edited input files and this proposal, not regenerated outputs. The rebuild rewrites `outputs/history/board_2026-12-05.csv` and `outputs/history_v1.1/board_2026-12-05.csv`, which are the pre-event snapshots for UFC 335 and must not change after that event (PREREGISTRATION section 3). Merging is safe now: the next workflow run will have data through Dec 12, so it writes `board_2026-12-12.csv` and leaves the Dec 5 snapshots alone. I also ran a preview build with the UFC 335 data in a scratch copy, with the committed Dec 5 snapshots restored first. Section 3B shows what to expect from it.

## 1. Proposed changes

### 1A. Carried from the unmerged 2026-12-07 review (unchanged)

Full reasons and sources are in each entry's comment and in that branch's PROPOSAL.md.

| # | File | Entry | Source (first listed) |
|---|---|---|---|
| 1 | `config/roster_exclusions.yaml` | Virna Jandiroba, released, since 2026-11-18 | https://cagesidepress.com/2026/11/18/third-ranked-ufc-strawweight-virna-jandiroba-announces-her-release/ |
| 2 | same | Norma Dumont, release granted, since 2026-11-10 | https://cagesidepress.com/2026/11/10/norma-dumont-granted-release-from-ufc/ |
| 3 | same | Wellington Turman, released, since 2026-11-18 | https://agentmma.com/news/93035-ryan-hall-and-wellington-turman-released-from-ufc-roster |
| 4 to 6 | same | Giga Chikadze, William Gomis, Douglas Silva de Andrade, released, since 2026-11-21 | https://cagesidepress.com/2026/11/22/chikadze-gomis-among-latest-fighters-gone-from-ufc/ |
| 7 | same | Rinat Fakhretdinov, not re-signed, since 2025-12-23 | https://www.lowkickmma.com/ufc-decides-not-to-re-sign-rinat-fakhretdinov/ |
| 8 | same | Martin Buday, not re-signed, since 2025-07-31 | https://www.si.com/fannation/mma/news/ufc-shockingly-re-sign-ranked-heavyweight-martin-buday |
| 9, 10 | same | Montse Rendon and Luan Lacerda, released, since 2026-03-27 | https://www.sportbible.com/mma/ufc/ufc-roster-cuts-dana-white-mma-477417-20260327 |
| 11 | same | Rhys McKee, removed, since 2026-01-06 | https://www.si.com/fannation/mma/news/ufc-cut-rhys-mckee-22-fight-mma-veteran-debuted-khamzat-chimaev |
| 12 | `config/short_notice.yaml` | Roman Kopylov, 2026-12-05 (about 3 days' notice; won the main event) | https://cagesidepress.com/2026/12/03/ufc-saudi-arab-new-headliner-roman-kopylov-israel-adesanya/ |
| 13 | same | Chris Ewert, 2026-12-12 (about 12 days' notice). The bout took place: Pinas won by TKO in round 1, at light heavyweight. | https://heavy.com/sports/ufc/damian-pinas-new-opponent-ufc-335/ |
| 14 | `data/external/ufc_meta.csv` | Meta release of 2026-11-21 (176 rows) | https://www.ufc.com/rankings |

The Gutierrez and Haddon short-notice entries already on main (Nov 30 review) are now confirmed: the bout took place, and Haddon won by rear-naked choke in round 2.

### 1B. New this week

| # | File | Change | Why | Source |
|---|---|---|---|---|
| 15 | `config/roster_exclusions.yaml` | Lucas Almeida, since 2026-02-10 | Removed from the roster in the same Feb 10, 2026 update as Alex Morono and Javid Basharat, who are already excluded. Missed at the time. He is Featherweight #90 on main, so no top-30 effect. | https://wp.mmanews.com/?p=144750 (headline "UFC Roster: Alex Morono, Javid Basharat, Lucas Almeida Removed") ; https://www.sherdog.com/news/news/Recently-Victorious-Fighter-24Time-Octagon-Vet-Removed-from-UFC-Roster-200103 |
| 16 | `config/layoffs.yaml` | Miranda Maverick, since 2025-06-16, until null | Tore her ACL in the June 14, 2025 loss to Rose Namajunas, disclosed it June 16 and had surgery booked. She has not fought since and is booked against Eduarda Moura at UFC Cleveland, Feb 13, 2027 (609 days, inside the 730-day injury limit). Without the entry she reached 540 days on Dec 6 and drops off the Women's Flyweight board (#11 on main) at the next rebuild. Set `until` to Feb 13, 2027 once she fights. | https://bloodyelbow.com/2025/06/15/miranda-maverick-reveals-significant-leg-injury-suffered-in-ufc-atlanta-loss-to-former-champion-rose-namajunas ; https://www.bjpenn.com/mma-news/miranda-maverick/miranda-maverick-confirms-surgery-is-booked-after-ufc-atlanta-loss ; booking: https://www.rotowire.com/mma/player/miranda-maverick-2040 (citing Heavy, Dec 10, 2026) |
| 17 | `config/short_notice.yaml` | King Green, 2026-12-12 | Rematch with Jared Gordon at 165 lb, added to UFC 335 and first reported Dec 4: 8 days' notice. Green lost by UD. | https://heavy.com/sports/ufc/ufc-335-gets-short-notice-rematch/ ; https://cagesidepress.com/2026/12/10/jared-gordon-eyes-redemption-against-king-green-in-short-notice-rematch/ |
| 18 | same | Jared Gordon, 2026-12-12 | Same bout. Gordon won by UD. | same |
| 19 | same | Malcolm Wellmaker, 2026-12-12 | Late-added bout against John Yannis at 145 lb, offered Wednesday Dec 2 and reported Dec 4 (MMA Junkie): about 10 days' notice. Wellmaker lost by split decision. | https://heavy.com/sports/ufc/malcolm-wellmaker-short-notice-ufc-335/ ; https://www.essentiallysports.com/ufc-mma-news-two-new-fights-added-to-ufc-335-while-prospects-debut-put-on-hold/ |
| 20 | same | John Yannis, 2026-12-12 | Same bout. Yannis won by split decision. | same |
| 21 | `data/external/ufc_media.csv` | Appended the UFC media panel release of 2026-12-08 (176 rows, champion = rank 0, no interim champions) | Weekly refresh; it reflects the Dec 5 results (Kopylov #10, Adesanya #13). I checked it row by row against the 2026-12-08 release in `data/raw/ufc_rankings_history.csv`: every row matches except the three known spelling variants (Patricio Pitbull/Freire, Błachowicz, Cortes Acosta). Ties are kept as shown (Pantoja/Kape 1, Evloev/Lopes 1, Peña/Edwards 2, Erceg/Sumudaerji 12, McGhee/Figueiredo 12). | https://www.ufc.com/rankings |
| 22 | `data/external/ufc_meta.csv` | Appended the Meta release of 2026-12-05 ("Last updated: Saturday, Dec. 05"), 176 rows | 11 rows differ from Nov 21. Nine are middleweight, flyweight, bantamweight and welterweight changes around the Dec 5 card (Kopylov up, Adesanya down, Andrusca and Jafel Filho in, Amosov and Jacobe Smith swapped). The Mizuki/Yan Xiaonan swap at 10 and 11 has no bout behind it. Name spellings already in the file (for example Lone’er Kavanagh) are kept. I could not check the Meta section against a second source, so treat that swap as unverified. Meta is used for comparison only, never as a score input. | https://www.ufc.com/rankings |

Effect of items 21 and 22 on scores: none. `official_ranks` reads `ufc_media.csv` only for dates after the last release in `ufc_rankings_history.csv`, which already holds Dec 8.

### Checked, nothing to add

- Retirements. Adesanya says he is not retiring and plans to return in 2027 (https://www.thescore.com/mma/news/3680399/adesanya-vows-to-fight-again-after-ufc-saudi-arabia-loss). I found no retirement announcement from Oliveira, King Green or any other UFC 335 fighter.
- Releases. I found no new release reports for Dec 1 to 14. Rows 3 and 4 of section 2 from last week still apply.
- Titles. Diego Lopes won the BMF belt, which is not a divisional title, so no entry. The interim welterweight title (Prates vs. Morales, UFC 336, Jan 30, 2027) has not been won yet, and Makhachev is sitting out until after Ramadan, not injured, so no layoff or reserved entry (https://cagesidepress.com/2026/10/24/prates-vs-morales-for-interim-gold-van-vs-kape-announced-for-ufc-336/). Aspinall's and Shevchenko's reserved spots and layoffs stay open.
- Injuries. Veretennikov (out of UFC 335), Susurkaev (broken foot) and Tafa (ill during fight week) are short-term, so no entries.
- Division moves. Pinas's bout at 205 lb was a one-off short-notice booking. Diego Lopes fought at lightweight, but he has said the move may not be permanent (section 2, item 3). Yair Rodriguez's reported move to lightweight has no booked bout, and he is not on the board.
- Drug-test overturns. None new. One older case is not reflected in the data (section 2, item 1).
- Unmatched names. The only new row in `predictions/unmatched_names.csv` is Chris Ewert, who is now in UFCStats under the same spelling (fighter-details/54c2576b7f2f1f57). No alias needed.

## 2. Needs Brayton's judgment

1. Alibi Idiris's overturned win. His Feb 21, 2026 UD over Ode Osbourne (UFC Houston) was overturned to a no contest after a positive test for hydrochlorothiazide, with a 12-month CSAD suspension (https://cagesidepress.com/2026/03/31/ufcs-alibi-idiris-hit-with-12-month-ban-following-drug-test-failure/). UFCStats still records it as a win for Idiris, and `resume.apply_overturned` acts only on UFCStats "Failed Drug Test by" text, so no config file can apply the rule. Effect is small: Idiris is Flyweight #36 and Osbourne #48. Options: (a) wait for UFCStats to amend the record; (b) add a small dated, sourced data-correction file read by `apply_overturned`. Option (b) is a code change, so it would be logged under "Data corrections" in the changelog, with published snapshots left as they stand. Earlier reviews missed this case.
2. Andrusca vs. Osmanli pick (Dec 5). It was locked Nov 16 under ESPN's spelling "Mehemmedeli Osmanli", before the Nov 23 alias existed. `picks.grade` matches on the locked names without applying aliases, so the pick (Andrusca, 63.7%, who won by split decision) will void on Dec 16 under the 10-day rule. Appendix A says such picks are voided and listed for review, so this follows the protocol. Changing grading to apply aliases would alter how the ledger is scored; I propose no change and record it here.
3. Diego Lopes. In the preview build he stays at Featherweight #3 under the three-year rule after his lightweight KO of Oliveira. He said in October "after this fight we'll see if I stay or go back to 145" (https://www.lowkickmma.com/diego-lopes-on-why-he-moved-up-to-lightweight-and-if-move-is-permanent/). Add a Lightweight override only if he commits to 155.
4. Daniyalbekov short-notice entry (Dec 5). Still sourced only by AgentMMA (Nov 24, about 11 days' notice; https://agentmma.com/news/93285-anvarbek-daniyalbekov-to-make-ufc-debut-against-robert-brychek-on-dec-5). He won by UD. Not proposed.
5. Item 16 backdates Maverick's exemption to June 16, 2025. Committed snapshots are untouched, and later information does not change earlier eligibility (PREREGISTRATION section 4). Revert it if you would rather let her age off and re-enter when she fights.
6. Max Holloway (preview). He has the highest score in the lightweight division (+1.56) but lands at #5 after the head-to-head and title-cycle rules, because Oliveira (who beat him) fell to #4 after losing to Lopes. This is correct under v1.0 and is the kind of case shadow v1.1's solver was built for.
7. Stale test. `tests/test_disambiguation.py` line 217 hard-codes 12 bouts for the flyweight Bruno Silva. It needs updating to 13, or better, a check that does not depend on the count. Not changed here.
8. Still open from earlier weeks: the 17 "Not Fighting" names with no confirmed release; the Petersen and Petroski short-notice entries; Grant Dawson's "OUT" tag; and `picks_summary.json` reporting `feed_status.ok: true` when the ESPN feed was unreachable. It happened again in this run: the ESPN host is blocked from this environment, and the saved copy was used.

## 3. Board movements, top 15

### 3A. This branch versus main (data through Dec 5 on both)

| Division | Fighter | Main -> branch | Why |
|---|---|---|---|
| Women's Strawweight | Virna Jandiroba | 3 -> removed | Item 1 |
| | Iasmin Lucindo | 5 -> 3 | Moves ahead of Robertson through the title-cycle rule once Jandiroba's slot opens |
| | Gomes, Kline, Godinez, Thainara, Amorim, Luciano, Andrade, Piera Rodriguez, Dyer, Pennington | each up one (6 through 15 -> 5 through 14) | |
| | Tabatha Ricci | 16 -> 15 | |
| Women's Bantamweight | Norma Dumont | 5 -> removed | Item 2 |
| | Ailin Perez | 3 -> 2 | |
| | Joselyne Edwards | 2 -> 3 | Her head-to-head lift on main came from a win over Dumont |
| | Luana Santos, Cavalcanti, Yana Santos, Milošević, Alice Pereira, Montague, Rosa, Chandler, Croden, Cornolle | each up one (6 through 15 -> 5 through 14) | |
| | Klaudia Sygula | 16 -> 15 | |
| Women's Flyweight | Miranda Maverick | 11 -> 10 | Item 16: inactivity penalty lifted (50 points); stays eligible |
| | Carli Judice | 10 -> 11 | |

No other division changes in its top 15.

### 3B. Expected once UFC 335 is ingested (preview build versus this branch)

| Division | Fighter | Move | Why |
|---|---|---|---|
| Heavyweight | Alex Pereira | 4 -> 1 | R2 KO of Pavlovich |
| | Volkov 1 -> 2, Pavlovich 2 -> 3, Hokit 5 -> 4, Blaydes 6 -> 5, Johnny Walker 3 -> 6 | | |
| Lightweight | Charles Oliveira | 1 -> 4 | R1 KO loss to Lopes |
| | Max Holloway | 2 -> 5 | No bout; kept below Oliveira by the head-to-head and title-cycle rules (section 2, item 6) |
| | Topuria 3 -> 1, Tsarukyan 4 -> 2, Pimblett 5 -> 3 | | |
| | King Green | 11 -> 21 | UD loss to Gordon (short notice halves the loss cost) |
| Flyweight | Brandon Moreno | 6 -> 2 | UD over Charles Johnson |
| | Horiguchi 2 -> 3, Almabayev 3 -> 6 | | |
| Middleweight | Damian Pinas | 16 -> 12 | R1 TKO of Ewert at 205 lb |
| Bantamweight | Cody Haddon | 20 -> 13 | Submission of Gutierrez (short-notice win, 1.2x) |
| Featherweight | Melquizael Costa | 20 -> 15 | |
| Women's Bantamweight | Michelle Montague | 10 -> 6 | Beat Cavalcanti (6 -> 8) by stoppage when Cavalcanti was injured |
| Women's Strawweight | Angela Hill | 25 -> 14 | UD over Shanelle Dyer (13 -> 15) |
| Light Heavyweight | Yakhyaev 9 -> 8, Rountree 8 -> 9 | | |

Diego Lopes stays at Featherweight #3 (section 2, item 3). Hooper vs. Padilla was a no contest (accidental low blow) and is not scored.

## 4. Audit trail items that look wrong or need judgment (`outputs/audit_top30.csv`)

- Title-cycle placements far from score order: Ian Machado Garry (Welterweight, score #1, placed #4, one day after stopping Amosov), Merab Dvalishvili (Bantamweight, score #1, placed #4), Amanda Nunes (Women's Bantamweight, score #1, placed #4), and in the preview Holloway. All are correct under v1.0's sequential rules. They are the board's most visible face-validity cost.
- Moves without a bout on the Dec 5 board: King Green 17 -> 11 and Raoni Barcelos 15 -> 10 (Bantamweight, head-to-head lift; now also a band outlier, band 10 to 15), Esteban Ribovics 16 -> 22.
- Still standing: Kevin Vallejos at Featherweight #1 on a thin resume (score order #4, lifted by head-to-head); Alexa Grasso at Women's Flyweight #1 from score order #4 by head-to-head.
- Board quality, this branch versus main: top-15 turnover 5 new holders (main 3); head-to-head conflicts 138, 41 within the top 15 (main 144 and 42); band outliers 3 (main 1); recent overrides 8 (the short-notice entries); moves of more than three places without a bout, 3 on both.

## 5. Forward validation (`outputs/forward_validation.json`, prospective since the Oct 1 freeze)

On main and on this branch (identical, since the committed snapshots are the same): the Dec 5 card added 8 primary bouts.

| Primary population (both scored) | Value |
|---|---|
| Bouts | 70 |
| REAL concordance | 58.6% (95% CI 46.9% to 69.4%) |
| REAL log loss | 0.725 |
| Results-only Elo log loss | 0.722 |
| Performance-adjusted Elo log loss | 0.732 |

| Secondary population | Bouts | REAL concordance |
|---|---|---|
| Both in the top 30 | 34 | 70.6% |
| Both in the top 15 | 18 | 77.8% |
| Title fights | 4 | 4 of 4 |

Where both fighters held an official rank (21 bouts), the official board was concordant in 52.4% and REAL in 71.4%. Preview with UFC 335, graded against the committed Dec 5 snapshot: 76 primary bouts, REAL concordance 57.9% (46.7% to 68.4%), REAL log loss 0.716 against 0.719 (results-only Elo) and 0.729 (performance-adjusted Elo). Interim and descriptive only (PREREGISTRATION section 2).

## 6. Picks record (`outputs/picks_summary.json`)

- Graded 91: 53 correct, 38 incorrect (58.2%, Wilson 95% 48.0% to 67.8%). Log loss 0.690 against 0.693 for a coin flip. Dec 5: 7 of 10 on the original card plus the Adesanya vs. Kopylov lock (incorrect), 2 no-pick.
- On the same bouts: results-only Elo 50.5% (log loss 0.694); REAL board 50.0% (58 bouts, 0.754); shadow v1.1 66.3% (89 bouts, 0.664). Market at lock (57 bouts) 73.7% (0.636) against the model's 63.2% (0.672).
- Pending 17: 3 from Dec 5 and 14 from UFC 335.
- Void 15 so far; no-pick 9.
- Expected next. Once UFC 335 is graded (preview): 102 graded, 58 correct, 44 incorrect (56.9%, Wilson 47.2% to 66.1%), log loss 0.688. UFC 335 went 5 of 11, with 1 no-pick (Phillips vs. Ewing). Hooper vs. Padilla voids as a no contest.
- Voids expected under the 10-day rule: on Dec 16, Adesanya vs. Magomedov (Magomedov withdrew), Spivac vs. Pinto (cancelled) and Andrusca vs. Osmanli (name mismatch, section 2, item 2); about Dec 23, Pinas vs. Susurkaev (replaced by Ewert, which was locked separately).

Sources: every URL in the tables above, plus https://www.ufc.com/rankings for the official and Meta boards, and https://www.thescore.com/mma/news/3672594/ufc-335-oliveira-vs-lopes-live-results-analysis and https://mymmanews.com/ufc-335-results-oliveira-vs-lopes/ for the UFC 335 results.
