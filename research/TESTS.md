# 0.5.38 raid dispels

Auto mode checks leadership and known friendly removal spells. Simulated mage, druid, shaman, priest, paladin and warlock pet spells, mixed effects, promotion, blocked fields, preview, removal, 40 fixed unit buttons and combat lockdown. These tests do not exercise Blizzard secure execution, real spell range, immunity or live combat restrictions. Unknown types are skipped. Verify keypress targeting on a friendly raid member outside combat first. Keep native raid frames visible.

The 55,589 historical and 13,494 recent mapped observations retained prior timing scores. Three missed-event patterns, 207 combinations and the 135,000 update stress simulation passed.

# 0.5.37 icon checks

All 49 registered harmful aura IDs across 45 mechanics were exercised in all three modes with readable and unavailable durations. The 294 simulated cases check both action and name. No countdown is drawn for an untimed notice. The three-slot icon row gives personal auras priority. No live client or font-fit verification. The historical 55,589 observations and recent 13,494 observations retained the prior scores.

# 0.5.36 evidence and limitations

Compared with the byte-verified [0.5.35 release](https://github.com/Tanrs12/intent-raid-guides/commit/9725da6). No live IRT raid test. The [coverage matrix](../INTentCoverage036.csv) includes 23 encounters, 157 mechanics and 83 historical candidates. A candidate is not an implemented mechanic. Missing data, event-only mechanics and estimates must be interpreted separately. The guide and ZIP are checked against the same registry.

## Observations

[Warcraft Logs Forever rankings](https://forever.warcraftlogs.com/zone/rankings/3003/) returned 50 results on page one for each of the twins and Del’lynar, two Sonya results and no Umbrinoth result. Four, four and two ranked kills were queried for enemy casts and aggregate debuff applications. Per-mechanic evidence links are in the registry. The 399-pull dataset includes kills and wipes. Datasets may overlap and informed tuning. They are not independent blind tests.

The engine was sampled two seconds before mapped events. A window match allows a two-second tolerance outside either end. The strict comparison uses the earliest bound. The replay prefers starts and groups same-mechanic events less than two seconds apart. A twin match does not establish that both warnings were delivered. The NPC replay supplies the logged actor ID on a simulated unit. No evidence of actual client visibility is implied.

| Replay | 0.5.35 | 0.5.36 |
|---|---:|---:|
| Historical window matches | 37,479 / 55,589 | 37,479 / 55,589 |
| Historical strict | 23,174 | 23,174 |
| 399 pulls, readable actors | 7,147 / 12,040 | 8,338 / 13,494 |
| 399 pulls, no actor injection | 7,147 / 12,040 | 7,153 / 13,494 |
| Ten ranked kills, readable actors | 192 / 334 | 282 / 444 |
| Passion Nova window, 399 pulls | 433 / 949 | 691 / 949 |
| Passion Nova strict, 399 pulls | 287 / 949 | 332 / 949 |
| Arcane Orb window | 288 / 295 | 294 / 295 |

Ravish adds 1,454 mapped observations. It matched 927 with readable actor IDs and none without. Therefore totals alone cannot show accuracy improvement. Nova and Ravish share one HUD slot per ability, showing the earliest available actor prediction. An unidentified cast falls back to the common path. Shadow Strike can follow Kick too quickly for a two-second warning. Only matching aura IDs drive new personal messages. Damage aura 1310753 is excluded from Raven selection.

## Simulation

Lua 5.1 compilation, 207 boss, role and mode combinations, 20,000 randomized source operations, three missing-cast patterns, phase changes, interrupts, duplicate success, portal cleanup, secret fields, source expiry, late auras, kills and wipes. The 2,014-pull missed-trigger replays had zero individual window losses versus 0.5.35 in the three tested patterns. Simulated three hours across 36 pulls and 135,000 updates with 37 mock frames and 20 fight logs. Post-collection Lua memory was about 3.5 MiB at pulls 24 and 36. These are harness values. Actual frame rate, combat lockdown, taint, reconnect and visual/audio conflicts need live evidence.

## Source decisions

[BigWigs Core](https://github.com/BigWigsMods/BigWigs/compare/v431.1...0fd0ed4) changed exclusions, locale and lint configuration. BigWigs Forever remained at 12.1.10. [DBM core](https://github.com/DeadlyBossMods/DeadlyBossMods/compare/12.1.30...c9f3053) reduced logging. [DBM Vanilla](https://github.com/DeadlyBossMods/DBM-Vanilla/compare/r844...17ea44b) registered four modules. TormentoftheSayaad identifies encounter 3485. Registration is not a rotation. Umbrinoth berserk remains unverified.

[Naowh 2.1.5](https://www.curseforge.com/wow/addons/naowhforever/files/10313184), [2.1.6](https://www.curseforge.com/wow/addons/naowhforever/files/10319653) and [2.2.0](https://www.curseforge.com/wow/addons/naowhforever/files/10348997) were compared. The Raid Tools engine now accepts multiple NPCs and skips boss-specific reminders without sight of a boss. Use verified IDs rather than assuming a target. Preserve upstream conditional warnings. Fojji and ForeverAuras version metadata is listed separately. Supported native boolean presentation does not reveal the underlying target and cannot prove that a sound is safe to suppress.

[Blizzard December 15](https://worldofwarcraft.blizzard.com/en-us/news/24315281/wow-forever-hotfixes-december-15-2026) confirms four Lunar Mark targets and a Del’lynar end fix. No separate official December 16 raid change was verified. Video references include the [Hyjal guide](https://www.youtube.com/watch?v=SjNiopM-cUA), [Barrow opening wing](https://www.youtube.com/watch?v=NefckV7aA5A), [twins](https://www.youtube.com/watch?v=qxyA_XlU9l4) and [Del’lynar](https://www.youtube.com/watch?v=UqSWPU3RVQE). Video listings and prior notes are contextual. No frame-level proof of new personal assignments is claimed.
