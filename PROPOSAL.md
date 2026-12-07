# Weekly review proposal, 2026-12-07

Prepared by the scheduled weekly review for Brayton's approval. Nothing here is merged. Weights, rules, thresholds and `config/weights.yaml` are unchanged (frozen v1.0). Merging this branch approves every change below. To reject one, revert that line before merging.

Events covered: UFC Fight Night, Dec 5, Riyadh (Adesanya vs. Kopylov). It is not in the bout data yet: `data/raw/ufc_event_details.csv`, and the upstream Greco1899 scraper checked at 13:50 UTC today, still end at UFC Qatar (Nov 21). The Dec 5 results will reach the boards through the scheduled workflow once UFCStats is re-scraped. Next card: UFC 335, Dec 12, Las Vegas (Oliveira vs. Lopes).

Build. `PYTHONPATH=src python3 -m mmalab.run_all --quick` ran clean on this branch; `mmalab.checks --ref origin/main` passes; `pytest tests` passes (245 passed, 1 xfailed). The rebuild changed boards (section 3), but this branch carries only the three edited input files and this proposal. It does not carry the regenerated outputs. Two reasons: the rebuild rewrote `outputs/history/board_2026-11-21.csv` and `outputs/history_v1.1/board_2026-11-21.csv`, and those are the pre-event snapshots for Dec 5, which must not be rewritten after the event (PREREGISTRATION section 3); and the Monday and Friday workflow commits regenerate every output anyway, so committing them here would only create merge conflicts. After merging, run the `weekly-boards` workflow by hand (it has `workflow_dispatch`), or wait for Friday's run. Merging before Dec 12 matters: the snapshot the workflow writes before UFC 335 should already exclude the released fighters.

## 1. Proposed changes

### Roster exclusions (`config/roster_exclusions.yaml`)

The first six are new since the last review. The next five are older departures that earlier reviews missed. I found them by checking a list of fighters ufc.com now marks "Not Fighting" against the exclusions file, and confirmed each one separately.

| # | Fighter | Board now | Since | Why | Source |
|---|---|---|---|---|---|
| 1 | Virna Jandiroba | Women's Strawweight #3 | 2026-11-18 | Released; she announced it Nov 18 after the Nov 7 loss | https://cagesidepress.com/2026/11/18/third-ranked-ufc-strawweight-virna-jandiroba-announces-her-release/ ; https://heavy.com/sports/ufc/virna-jandiroba-released-by-the-ufc/ |
| 2 | Norma Dumont | Women's Bantamweight #5 | 2026-11-10 | Asked for and was granted her release, which she announced Nov 10 (leaning toward boxing) | https://cagesidepress.com/2026/11/10/norma-dumont-granted-release-from-ufc/ ; https://heavy.com/sports/ufc/norma-dumont-shockingly-released/ |
| 3 | Wellington Turman | Welterweight #73 | 2026-11-18 | Released, reported by MMA Fighting; ufc.com shows "Not Fighting" | https://agentmma.com/news/93035-ryan-hall-and-wellington-turman-released-from-ufc-roster (citing MMA Fighting) ; https://www.ufcalendar.com/blog/who-left-the-ufc-roster-2026 |
| 4 | Giga Chikadze | Featherweight #85 | 2026-11-21 | Released (UFC Roster Watch, confirmed by Adam Martin) | https://cagesidepress.com/2026/11/22/chikadze-gomis-among-latest-fighters-gone-from-ufc/ ; https://www.essentiallysports.com/ufc-mma-news-ufc-parts-ways-with-three-more-fighters-including-giga-chikadze-as-two-thousand-twenty-six-roster-purge-continues/ |
| 5 | William Gomis | Featherweight #37 | 2026-11-21 | Same report | Same |
| 6 | Douglas Silva de Andrade | Featherweight #66 | 2026-11-21 | Same report | Same |
| 7 | Rinat Fakhretdinov | Welterweight #16 | 2025-12-23 | Not re-signed after fighting out his deal; confirmed by Nolan King (MMA Junkie) | https://www.lowkickmma.com/ufc-decides-not-to-re-sign-rinat-fakhretdinov/ ; https://www.bjpenn.com/mma-news/rinat-fakhretdinov/rinat-fakhretdinov-and-ufc-part-ways-not-re-signed-after-sub-1-minute-ko |
| 8 | Martin Buday | Heavyweight #32 | 2025-07-31 | Not re-signed; he announced it on X July 31, 2025 | https://www.si.com/fannation/mma/news/ufc-shockingly-re-sign-ranked-heavyweight-martin-buday |
| 9 | Montse Rendon | Women's Bantamweight #18 | 2026-03-27 | Released after the Mar 14 loss (MMA Fighting) | https://www.sportbible.com/mma/ufc/ufc-roster-cuts-dana-white-mma-477417-20260327 |
| 10 | Luan Lacerda | Bantamweight #62 | 2026-03-27 | Released after the Mar 14 loss (MMA Fighting); confirmed by Lacerda on Instagram | Same |
| 11 | Rhys McKee | Welterweight #76 | 2026-01-06 | Removed from the roster Jan 6, 2026 | https://www.si.com/fannation/mma/news/ufc-cut-rhys-mckee-22-fight-mma-veteran-debuted-khamzat-chimaev |

The backdated entries (7 to 11) change only boards built from now on. Committed snapshots are never rewritten, and later roster information does not change earlier eligibility (PREREGISTRATION section 4).

### Short notice (`config/short_notice.yaml`)

| # | Fighter | Date | Why | Source |
|---|---|---|---|---|
| 12 | Roman Kopylov | 2026-12-05 | Replaced Shara Magomedov (withdrew, illness) against Israel Adesanya in the main event. First reported Dec 2, confirmed by the UFC Dec 3: about 3 days' notice. Kopylov won by unanimous decision (49-46, 48-47, 48-47), so the 1.2x win weight applies once the bout reaches the data. | https://cagesidepress.com/2026/12/03/ufc-saudi-arab-new-headliner-roman-kopylov-israel-adesanya/ ; https://cagesidepress.com/2026/12/05/ufc-saudi-arabia-roman-kopylov-looks-strong-on-short-notice-beats-ex-champ-adesanya-soundly/ |
| 13 | Chris Ewert | 2026-12-12 | Replaced Baisangur Susurkaev (broken foot) against Damian Pinas at UFC 335. Reported Nov 30, about 12 days' notice; the bout moved to 205 lb. Applies only if the bout takes place; revert if it falls through. | https://heavy.com/sports/ufc/damian-pinas-new-opponent-ufc-335/ ; https://agentmma.com/news/93450-baisangur-susurkaev-out-of-ufc-335-fight-with-damian-pinas-after-breaking-foot |

### Rankings data

| # | File | Change | Source |
|---|---|---|---|
| 14 | `data/external/ufc_meta.csv` | Appended the current Meta UFC Rankings release (176 rows, 11 divisions, champion = rank 0, no interim champions), `as_of` 2026-11-21 ("Last updated: Saturday, Nov. 21" on the page). The file had been stuck at Oct 31 because last week's fetch was cut off before the Meta section. This week the whole section came through. Consistent with the releases above, Jandiroba and Dumont are no longer listed. New names: Tallison Teixeira, Talita Alencar, Nina Milošević, Nathaniel Wood. Meta is used for comparison only, never as a score input. | https://www.ufc.com/rankings |
| - | `data/external/ufc_media.csv` | No change. The media panel on the page is row-for-row identical to the 2026-11-24 release already in the file, and it has not been updated since UFC Saudi Arabia. Official rank at fight time is current. | https://www.ufc.com/rankings |

### Checked, nothing to add

- Unmatched names. The only new row in `predictions/unmatched_names.csv` is Anvarbek Daniyalbekov (Dec 5). He is in UFCStats under the same spelling (fighter-details/859e0dafd04fe1ca), so no alias is needed. Osmanli and Letho Duclos already have aliases from Nov 23.
- Titles. None vacated, stripped or newly won; no new interim titles or reserved spots. Aspinall's and Shevchenko's reserved spots and layoffs remain open.
- Injuries and layoffs. Magomedov (illness, Dec 5), Serghei Spivac (Spivac vs. Pinto cancelled), Susurkaev (broken foot), Nikolay Veretennikov (out of UFC 335) and Adesanya (foot injury disclosed after the loss) all have short-term or unspecified injuries. None amounts to a documented long layoff, so no layoff entries.
- Retirements. Adesanya (fifth straight loss) has announced nothing. Garbrandt's planned Feb 2027 retirement is still only a plan.
- Drug-test overturns. None. Manon Fiorot's three-month ostarine suspension (Noche UFC, Sept 12) concerns a bout she lost, which was not overturned. Igor Cavalcanti's positive test came from a Contender Series bout, not a UFC result.
- Division moves. None announced.

## 2. Needs Brayton's judgment

1. **Daniyalbekov short-notice entry (Dec 5, not proposed).** The bout went ahead. It was reported Nov 24 (AgentMMA) and Nov 28 (EssentiallySports relaying Vestnik MMA), about 11 days out. I still have no UFC or major-outlet confirmation of when he was booked. Add `{fighter: "Anvarbek Daniyalbekov", date: 2026-12-05, ...}` if you accept those sources.
2. **Other "Not Fighting" fighters with no confirmed release.** ufc.com marks these as off the roster, but I found no report that confirms it, so none is proposed: Muhammad Naimov (FW #76), Dennis Buzukja (FW #92), Aoriqileng (BW #76), Bruno Lopes (LHW #45), Tuco Tokkos (LHW #37), Ivan Erslan (LHW #40), Daniel Barez (FLW #43), Vince Morales (BW #83), Lando Vannata (LW #91), Bruna Brasil (WSW #42), Antonio Trocoli (MW #72), Shem Rock (LW #79), Jesus Aguilar (FLW #35), Kris Moutinho (BW #78), Erik Silva (FW #82), Jamie Mullarkey (LW #84), Adam Fugitt (WW #70). None is in a top 30.
3. **Julianna Peña** (Women's Bantamweight #9 on main, #8 here) is at 533 days on the Nov 21 board. She leaves the first board built with the Dec 5 results (547 days). No documented injury exists; her Nov 14 appearance was in RAF freestyle wrestling, not the UFC. No entry proposed.
4. **Item 13 is dated for a future bout.** Revert it if Ewert vs. Pinas falls through. The Gutierrez/Haddon entries from last week are in the same position.
5. Still open from earlier weeks: Petersen and Petroski short-notice entries (aggregator-only sources), and Grant Dawson's "OUT" tag.

## 3. Board movements, top 15 (this branch's rebuild versus main)

Data through Nov 21 on both sides. Only roster exclusions move anyone.

| Division | Fighter | Main -> branch | Why |
|---|---|---|---|
| Women's Strawweight | Virna Jandiroba | 3 -> removed | Item 1 |
| | Iasmin Lucindo | 5 -> 3 | Moves ahead of Gillian Robertson (#4) under the title-cycle rule once Jandiroba's slot opens |
| | Denise Gomes, Fatima Kline, Loopy Godinez, Alexia Thainara, Jaqueline Amorim, Stephanie Luciano, Jessica Andrade, Piera Rodriguez, Shanelle Dyer, Tecia Pennington | each up one (6 -> 5 through 15 -> 14) | |
| | Tabatha Ricci | 16 -> 15 | |
| Women's Bantamweight | Norma Dumont | 5 -> removed | Item 2 |
| | Ailin Perez | 3 -> 2 | |
| | Joselyne Edwards | 2 -> 3 | On main she was lifted over Dumont by the head-to-head rule; with Dumont gone, score order puts Perez ahead |
| | Luana Santos, Jacqueline Cavalcanti, Yana Santos, Julianna Peña, Nina Milošević, Alice Pereira, Michelle Montague, Karol Rosa, Chelsea Chandler, Melissa Croden | each up one (6 -> 5 through 15 -> 14) | |
| | Nora Cornolle | 16 -> 15 | |

No other division changes in its top 15. Fakhretdinov was Welterweight #16, so the welterweight top 15 holds while #17 to #30 each move up one. Removing fighters from a division also changes the scaling inside that division, so displayed scores move by about 0.01 to 0.04 everywhere, without changing order elsewhere.

The Dec 5 results are not in any board yet. When they arrive, expect Kopylov (MW #22) to rise and Adesanya (MW #25) to fall, Machado Garry (stopped Amosov in round 4) and Mairon Santos to gain, and Peña to leave the women's bantamweight board.

## 4. Audit trail items that look wrong or need judgment

- **Missed releases.** Jandiroba (#3) and Dumont (#5) stayed on the board for three and four weeks after announcing their releases themselves, and Fakhretdinov had been on the welterweight board almost a year after leaving. Items 1, 2 and 7 fix those cases. Going forward, I will check the ufc.com "Not Fighting" list against the exclusions file every week.
- **Iasmin Lucindo at Women's Strawweight #3** (ledger 2.5, one top-10 win) rises only because the title-cycle rule keeps Robertson, who has the higher score, below her. That is correct under v1.0 but thin as a resume.
- **Joselyne Edwards' placement depended on a released fighter.** The head-to-head lift that put her at #2 on main came from a win over Dumont. With Dumont excluded she drops to #3. Correct under the rules.
- Still standing from last week: Almabayev at Flyweight #3 after a loss; Royval down four places without a bout; Vallejos at Featherweight #1 on a thin resume; Medić up three places through calendar aging.
- Board quality (`outputs/board_quality.json`, this branch's rebuild): top-15 turnover rises from 2 to 4 new holders (0.024); head-to-head conflicts fall from 144 to 137 (40 within the top 15, from 42); the recent-override count rises from 7 to 14 with items 1 to 6, 12 and 13; moves of more than three places without a bout stay at 2.
- Small tooling issue: this run could not reach the ESPN schedule feed (`URLError`; it used the saved copy, so no picks were locked), yet `picks_summary.json` reports `feed_status.ok: true` with a fresh timestamp. Worth a look, so the status field means "fetched live" rather than "had a copy".

## 5. Forward validation (outputs/forward_validation.json, prospective since the Oct 1 freeze)

Unchanged, since no bouts were added and committed snapshots are untouched.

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

- Graded 80: 46 correct, 34 incorrect (57.5%, Wilson 95% 46.6% to 67.7%). Log loss 0.689 against 0.693 for a coin flip. Unchanged, because Dec 5 is not graded yet.
- On the same bouts: results-only Elo 50.0% (log loss 0.704); REAL board 47.1% (51 bouts); shadow v1.1 64.1% (log loss 0.679, 78 bouts). Market at lock (48 bouts): 75.0% (0.622) against the model's 62.5% (0.674). Where model and market disagreed (16 bouts), the market was right 11 times and the model 5.
- Pending 26: 16 for Dec 5 (14 picks, 2 no-pick) and 10 for UFC 335 (9 picks, 1 no-pick).
- Expected voids under the 10-day rule. On Dec 5: Adesanya vs. Magomedov (Magomedov withdrew; the Adesanya vs. Kopylov bout was locked separately on Dec 4) and Spivac vs. Pinto (scrapped after a Spivac injury), voiding about Dec 15. On Dec 12: Pinas vs. Susurkaev (Susurkaev withdrew), voiding about Dec 22. Ewert vs. Pinas is not locked yet. Humphrey vs. Veretennikov was never locked and is off after Veretennikov withdrew. Friday's workflow run can lock Ewert vs. Pinas if the schedule feed lists it.
- Void 15 so far; no-pick 7. No new voids this week.

Sources: every URL in the tables above, plus https://www.ufc.com/rankings for the official and Meta boards.
