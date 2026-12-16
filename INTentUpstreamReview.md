# INTent Raid Tools 0.5.35 preview

16 December 2026 · Compared against the verified 0.5.34 guild archive. The stable channel remains unchanged.

## How to read the tests

The engine replays readable enemy casts with simulated time. An estimate counts as a window match if the observation falls inside the predicted range or within two seconds of it. The stricter measure checks the earliest deadline within two seconds. Neither score measures live warning reliability. A cast-only mechanic can have no advance timer. The replay cannot reproduce restricted client data, latency or personal targeting.

* On the same 55,589 observations across 2,014 historical pulls, window matches increased from 33,853 to 37,479. Earliest deadlines increased from 20,928 to 23,174. Fourth and later window matches reached 18,691 of 27,047.
* The 399 recent pulls from 28 reports include 171 kills. The preview mapped 12,040 observations with 7,147 window matches and 5,703 earliest-deadline matches. The old build mapped 8,019 observations. These samples informed tuning. They are not a blind validation set.
* Dropping second and third triggers gave 35,855 window matches versus 32,338 previously, including 717 individual losses. Older Priestess openings differ from recent pulls. Onyxia ground timings, overlapping novas and unobserved intermissions still need live data.
* Lua 5.1 compilation, 207 simulated role and mode combinations, overlapping sources, 20,000 randomized operations, channel and interrupt cases, and kill and wipe resets were exercised. The [coverage matrix](INTentCoverage035.csv) separates recent observed casts, simulations and unverified candidates.

## Source review

[BigWigs Forever changes](https://github.com/BigWigsMods/BigWigs_Forever/compare/v12.1.6...v12.1.10) · [Blizzard hotfixes](https://worldofwarcraft.blizzard.com/en-us/news/24315281/wow-forever-hotfixes-december-15-2026)

* d8b49c3 and 61373c1 changed Onyxia cast correlation and guard timing. Use the first air cast as a fallback and allow Ignite to refine Nova. NPC 267197 appears in the logs. The original source handles off-screen polling.
* 61373c1 and 02adf76 changed Council actors, form callbacks and Priestess phases. Logs place Cat about 14.55 seconds after the recorded Roar, so the shorter callback offset is unsuitable for a raw cast. Recent Priestess pulls open Fire, Mark, Starfall. Four players receive Lunar Mark after the hotfix.
* b514e6f changed Bandalar and Gloomlurker duration checks and fallback schedules. Roots now anchors Wrath. Beseech and Wail can delay an imminent Blow.
* 7d67938 and e3c45ce added the prison encounters and revised Orb pairs, twin casts and Shadows. The 26.5-second return is timed from the start of Shadows. Mark of the Raven uses separate cast and personal aura IDs.
* a5c476e registered Umbrinoth without ability logic. Five provisional groups come from just three partial pulls.
* Naowh 2.1.5 and 2.1.6 reminder import, sharing, roster and combat changes do not provide a new boss clock. The local 2.2.0 spell lists and display hooks were also checked. FojjiCore 4.1.21 and ForeverAuras 1.4.69 remain independent safety sources. Restricted values are never used to guess a player's identity. Keep original warnings active.

Archive SHA-256 `d4bf28fc0af8fc1803056db48870c8a5cea2d3266b5b5a4f51ccae1d38880056`


---

﻿# INTent Raid Tools upstream review - 2026-12-13

Baseline: preview 0.5.6, commit 3ebea59; stable 0.4.3. Local preview verified installed. No live pull validation obtained in this review.

| Source | Evidence inspected | Integration status |
| --- | --- | --- |
| BigWigs Forever v12.1.4 / c043a33 | Official release and commit listing; Onyxia timers from 0d43e77 | Already included in 0.5.6 preview according to its release notes. Local BigWigs Forever still 12.1.3. |
| BigWigs Forever fea3baf | Commit API patches: keyed ScheduleCallback, ScheduleCallbackAt, CancelCallback replace previous timer handles across encounter modules, including Alaro, Bandalar, Council, Onyxia and Barrow bosses | Internal upstream lifecycle change; no new timing values established by this review. Do not copy restricted cast inference into independent mode. Recheck core compatibility with next packaged version. |
| BigWigs Forever a5da4f6 | Onyxia GetTargetList replaces manual target scanning for living level 61 guard detection | Upstream phase detection improvement; no new independent cast identity or interval established. |
| Naowh Forever 2.0.1 | Installed RaidTools Engine.lua and Data/Raids.lua: BigWigs_Timer, StopBar, PauseBar, StopBars, Message, SetStage subscriptions; public release notes | New integration candidate: mode 2 currently listens to StartBar, which only fires when the BigWigs BAR flag is enabled; installed BigWigs core also emits Timer regardless of BAR flag. Prototype a mode-2-only fallback for disabled original bars; deduplicate when both events fire, keep mode 3 visible-bar policy, test stop/pause/resume and cleanup. Not implemented or tested here. |
| FojjiCore | Installed 4.1.8; public listing 4.1.10 dated 13 Dec | Encounter pack and exact 4.1.9/4.1.10 definitions not verified. No speculative ID or timing changes. |

Sources: https://github.com/BigWigsMods/BigWigs_Forever/releases ; https://github.com/BigWigsMods/BigWigs_Forever/commit/fea3baf ; https://github.com/BigWigsMods/BigWigs_Forever/commit/a5da4f6 ; https://github.com/naowh-gaming/NaowhForever/releases ; https://www.curseforge.com/wow/addons/fojjicore/files/10268007 .

Independent kill-log data and full regression suite still outstanding. Preserve preview 0.5.6 and stable 0.4.3; this is a source review, not a new addon release.

## 14 December 06:00 watch follow-up
Local baseline was 0.5.15, not public 0.5.6. Naowh installed 2.1.1; public 2.1.2-2.1.4 notes reviewed (text icons, tank/off-tank gate, native timeline reminders, pull backup, cast dedup). New implementation unavailable locally, no claim of source parity. IRT already supports native timeline, pull backups, cast dedup; fixed independently identified same-event ADDED restart. No new spell IDs or timing values from these release notes. FojjiCore installed 4.1.14, pack definitions not verified. BigWigs installed Forever 12.1.4 / core 430.1; public HEAD a7aae46f requires core >=431, so do not update encounter modules alone. Four commits since c043a33; full diff review incomplete. Existing mode 2 Timer/StartBar dedup present. Local cached research summary includes event samples across 11 Hyjal encounters; no new pull-level validation in this pass. Preview 0.5.16 passes native duplicate and existing engine tests; live validation outstanding. Sources: https://naowh.gg/forever/patches ; https://github.com/BigWigsMods/BigWigs_Forever/commit/a7aae46f19b47f4a4bafcac306b54e1464b70a23 ; https://www.curseforge.com/wow/addons/fojjicore/files/10277308 .

## 14 December hybrid engine follow-up
Installed Naowh 2.1.4 Engine.lua reviewed directly: BigWigs/DBM timer and message callbacks, timeline, casts, emotes, pull backups, phase schedules, cross-source alert dedup. IRT independently implemented hybrid arbitration, standby estimates, overlapping cancellation cleanup, bounded continuity in mode 2, equivalent native original-bar coverage. No proprietary code copied or new hidden-duration identity matching added. Installed BigWigs Forever 12.1.5/core 431; full module diff review still pending. No new spell IDs or timing values. DBM not installed, no adapter added; broader source integration and live raid validation outstanding. Preview 0.5.17; prior 19-boss/10-encounter regression and new hybrid callback tests passed.

## 14 December DBM, emote and Fojji follow-up
DBM public timer callback wiki, Core callback registration/Announce/Timer source and 19 Forever/Vanilla encounter modules audited for module identity. Named IDs mapped; 8 modules lack timer declarations. Optional mode 2 callback adapter implemented and mocked; no DBM installation/live validation. BigWigs 12.1.5 emote handlers inspected for Alaro, Kathris, Onyxia, Tangleclaw and Well. Only explicit readable Onyxia Deep Breath phrase added, supported by DBM Onyxia module examples and BigWigs emote rule; no arbitrary emote matching. FojjiCore 4.1.14 RaidPacks.lua RegisterCallback reports configuration changes, not live casts; no ForeverAuras encounter pack installed. Runtime integration pending. Preview 0.5.18, prior regression suite and new callback tests passed. Sources: https://github.com/DeadlyBossMods/DeadlyBossMods/wiki/%5BInfo%5D-DBM-Events ; https://github.com/DeadlyBossMods/DBM-Vanilla ; https://github.com/BigWigsMods/BigWigs_Forever .

## 14 December loader fix
User reported BigWigs premature load warning. Confirmed Loader.lua scans OptionalDeps against denylist containing BigWigs_Forever. Removed that dependency from IRT only; no direct LoadAddOn calls in IRT. BigWigs loader dependency and callback registration retained. Preview 0.5.19; no timer changes. In-client verification pending.

## 14 December Fojji integration
Installed DBM Core 12.1.29 and Forever module confirmed; actual Timer.lua begin/pause/resume/stop/update signatures inspected. ForeverAuras 1.4.63 installed and three Fojji raid packs present. Reviewed exposed dispatcher and registered metadata API; independently authored optional timer-event adapter using runtime matching and readable-value checks. No paid pack code/data copied into IRT. Mocked lifecycle, scope, dedup, priority and regression tests pass. Live event delivery and suppression interaction remain unverified. Preview 0.5.20.

## 14 December unified sources
Naowh 2.1.4 RT.Listen trace examined: shown duration is not a cooldown. Only explicit backup deadline followed by matching shown confirmation is accepted, as approximate. Other trace events not treated as exact lifecycle. Hybrid restores opted-in independent suppression for all sources; DBM global boss timer option stops callback production, so it is only suppressed in independent mode with consent. No paid pack code or data copied. Mocked tests passed; live validation outstanding. Preview 0.5.21.

## 14 December unified display preview
Option 1/2 saved-settings experiment passed: 89 Fojji timer overrides (68 HYJ, 17 BD, 4 ONY), all restored in hybrid; DBM setting restored, BigWigs Forever enabled, aura load/scripts untouched. Hyjal v1.2.0 and Barrow Deeps v1.0.4 imported, 20/22 controller script fingerprints changed. Independently authored runtime source-only registry and reversible matched DBM/Fojji alpha suppression in v0.5.22. No source engine disabled, no third-party code or paid data included. Unknown mechanic instructions unverified. Mocked tests passed; actual frame compatibility, Naowh output suppression, Fojji non-timer displays and detailed controller trigger review still pending. Stable remains unchanged.

## 14 December 16:09 hybrid continuity
Reviewed current installed source and private independent held-out WCL summary. Existing Sylvestris phase-3 windows supported by 64 matched events after Lightning Aura (within 2s: Ricochet 84.4%, Charged Shot 82.8% using evaluated model, not live verification). Kathris log summary and Fojji 1.2.0 notes support a 25s early-message guard; actual readable casts not rejected. BigWigs Sylvestris registers NPCs 257638 and 250071. Independent Hybrid verified NPC path, bounded phase/repeat windows, and stage precedence implemented in v0.5.23. Prior regression and new tests passed; stable unchanged. Installed FojjiCore 4.1.7 and BigWigs core v431 lag public 4.1.16 and v431.1; not upgraded in this release. Full source and HUD review outstanding.

## 14 December 16:15 Khalith and upstream update
Installed versions checked: BigWigs 431.1, Forever 12.1.6, FojjiCore/RaidTools 4.1.16, Naowh 2.1.4, DBM 12.1.29, ForeverAuras 1.4.63. Reviewed installed changelogs, six-file BigWigs Forever v12.1.5...v12.1.6 compare via public GitHub API, FojjiCore metadata interface and public release notes. Khalith now has revised Blight and actor-death handling. Cached independent WCL: 30 pulls/13 reports, 13 kills, first cast median 20.5785, 119 repeats median 25.54, 117 in 24–28s. Independently implemented bounded fallback and readable exact-actor death cleanup in 0.5.24; simulation and regression passed. Other upstream emphasis changes are not timer changes. Full Fojji core behavioral diff, Naowh visual suppression and external non-bar warnings still outstanding. No live validation or stable release change.

## 14 December shared HUD and source instructions
0.5.25-0.5.27 offline implementation: inspected Naowh 2.1.4 display frame lifecycle, reminder generation and trace paths; BigWigs 431.1 CastTimer contract; FojjiCore 4.1.16 public metadata/variant/sound interfaces and installed raid pack public event contracts for readable timed region states. Independently authored exact encounter and region matching bridges, no private pack scripts or assets distributed. Preserve unsupported originals and upstream audio. Fojji personal restricted targeting remains in source. Added 18 exact scoped cue entries, historical candidate audit included. 62 remain unresolved, not 62 confirmed missing active mechanics. Offline tests passed, live pending. Full old-to-new FojjiCore file diff not completed; stable unchanged.

## 14 December native conditional warning review
Reopened actual installed Chillhowl warning and verified event, exact key, region identity, readable duration and supported SetAlphaFromBoolean presentation contract. Native UI API documented at https://warcraft.wiki.gg/wiki/API_Frame_SetAlphaFromBoolean; Blizzard intent https://news.blizzard.com/en-gb/article/24246290/combat-philosophy-and-addon-disarmament-in-midnight. Independent IRT conditional text slot passes predicate directly to supported UI API without evaluating, storing, logging, inspecting resulting opacity, or deriving timing, logic or audio. Corrected Snowlder Toss ID 1302770. Mock tests both predicates and restoration passed; previous encounter and HUD regressions passed; no live validation. Stable unchanged; other opaque presentation contracts remain open.

## 15 December 2026, 0.5.29 preview
Naowh 2.1.4 and BigWigs Forever 12.1.7 cross-check. Council NPC 250084 cast Rip 50 times and Tiger's Fury 49 times across 12 kills. Stillwind cast Enrage once per kill in 23 kills. No fixed guard timer inferred. Checked against 12 Council and 23 Stillwind kills. Lua 5.1 syntax and simulated encounters in all three modes passed. Live raid testing pending.
