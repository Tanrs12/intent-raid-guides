# INTent Raid Tools upstream review - 2026-12-13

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
