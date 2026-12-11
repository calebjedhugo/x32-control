# Session Corrections Log

## 2026-12-11 — x32-board: KIDS PROGRAM (different layout). All moves kept. Engineer: "better than it ever has."

- **Layout** (labels, not the worship map): Music ch15 + Voices ch16 = computer split into two MONO channels (L = music,
  R = guide vocals, not linked); Steve ch8 (adult, powerful) + Mary ch9 (child, tiny) = headsets; Mic L/R ch2/5 = shared
  kids' handheld wireless on stands. All mics run very hot. Ambient L/R = livestream only (engineer). FX/bus map differs.
- **Voices ch16 trim -16 dB is INTENTIONAL** (guide track sits in the background; kids sing over it). I proposed
  raising it, engineer refused, and that was right. Its 3.2 kHz cut is kept for the same reason (keeps it behind the kids).
- **Split stereo pair inherited the music EQ on ch16.** Applied: both 340 Hz +2.8 → 377 Hz cut (Music -1.5, Voices -2.5;
  RTA buildup 375 Hz, Voices +6.4 dB prominence); Voices HPF off → 98 Hz.
- **Music pocket for the choir** (engineer's idea): band 1 low shelf 129 Hz -1.3 → bell 570 Hz -2; band 3 3.2k -2.3 → 3.3k
  -3.5 (kids' Mic R RTA: 570 Hz body, 3.3 kHz clarity).
- **Kids' mics ch2/5 (both)**: HPF 140 → 178; 10k shelf +2.8 → +1; comp attack 53 → 10 ms, release 23 → 100 ms; AudVerb
  send -4.2 → -7. Kept 390 Hz -4.5 (sits on the track's 375 Hz bump = bleed cut) and 3.1k +3. No bleed baseline possible.
- **Mary ch9**: comp thr -32.5 → -26; band 4 12.7k 0 → 2.1 kHz -2 (her 2.0-2.1k cluster = room ring zone). Engineer then
  re-staged her (gain down ~5 dB on the input, fader -4.9 → unity) and set thr -31 on my compensation math.
  **Lesson:** I compared a pre-restage speaking peak with a post-restage singing peak; the engineer caught it. Re-read
  levels after any gain change, and the input gain isn't readable (digital trim stayed 0). Engineer declined a fader ride:
  "effect is very different in real life than the numbers." Speech is ~9 dB above her singing on meters.
- **Steve ch8**: 391 Hz -5 → 447 Hz -4 (RTA buildup 431-462); 1.9k +3.2 → +1.5; 12.3k shelf +3 → +1. HPF 149 kept (I
  withdrew my "lower it" idea after the scan). Comp 3:1 at -24 kept.
- **RTA can't read intermittent speech**: Steve x3 (30/60/45 s) and Mic L x2 came back all-zero despite -23 to -31 dB
  meter peaks. The averaging includes the silent frames and drops below the -60 dB floor; longer windows make it worse.
  Singing (continuous) scanned fine at the same levels. A gated-averaging fix was proposed as a separate task. Workaround:
  scan during singing. RTA reads pre-mute (Steve scanned fine while muted).
- **Tooling**: `control.py` live drastic-move check refused an HPF on/off toggle (0→1). Fixed: integer params
  (toggles/indexes) are exempt; they're range-checked statically.

## 2026-11-08 — x32-board: violin, vocal audit, keyboard, bass. All applied moves in place at end.

- **Violin ch21 "less top heavy, rich low end", then "throaty" + "top popping"**: HPF 262 → 200 Hz (262 cut the G string;
  it was the March flute-feedback fix from when flute shared ch21); 286 Hz +0.2 → +2.5; 957 Hz +2.2 → -1 (RTA hump
  866-995 Hz sat under the boost = throaty); band 3 2.6k -1.5 → 2.3k -4.5 (RTA resonance 2.3 kHz, +10 dB prominence).
  Engineer: "blending nicely." No feedback reported after the HPF drop.
- **Vocal audit (RTA, band playing)**: applied Eva 1.78k +1 → 2.3k -2 (harsh 2.3k, +7 dB); Randy band 1 125 Hz 0 → 165 Hz -2
  (chest); John cut 480 → 270 Hz (buildup 200-264). Tammy/Sara/Bart fine — **first good Bart scan** (mid-centred 655 Hz,
  balanced). Kat too quiet to read; Jen not singing. Not confirmed by ear. Engineer then pulled Randy's fader 0.5 → -2.3.
- **2.3 kHz showed on two open mics (Eva + violin)** — possible ceiling re-entry. If it shows on a third, treat it at the
  Voices bus / main, not per channel.
- **Keyboard "can't hear it"**: KB-L/R ~-30 dB vs piano -16/-19; RTA content 150-330 Hz (230 Hz peak), nothing above 1k,
  under a -6 dB cut at 249 Hz. Applied 249 Hz -6 → -3.5 (linked: writing ch29 moved ch30). Engineer declined my +3 dB
  fader, nudged it himself -0.6 → +0.1.
- **Bass "low-mid hot spot" = the STAGE AMP**, not the channel. Bass DI reached the desk at -32 to -40 dB all morning
  (October: -11 with identical desk settings). Engineer raised gain (→ -13 dB peaks), turned the amp down, bass up in the
  house (fader 1.4 → 2.6). Channel RTA after the fix: 61 Hz fundamental, low mids ~25 dB down, no hot spot.
  Lesson: a quiet DI + a low-mid complaint → suspect stage volume before EQ.
- **Tooling — headamp read was WRONG**: `/ch/31/config/source` = 21 → I read `/headamp/020` (0 dB) and reported it; it didn't
  move when the engineer changed gain. Inputs likely come via stagebox/AES50 routing, so source N ≠ headamp N-1. Don't
  report headamp gain until the mapping is worked out (TECHNICAL.md TODO). `query.py <address>` still can't read EQ
  addresses — use `reliable_query` directly.
- Boot capture landed pre-service (main muted, meter window suspect) — expected; the 07:44 recapture was clean.

## 2026-11-04 — x32-board: flute ch10 and Eva ch8. All applied moves still in place at end of night.

- **Flute ch10 (new on A05)**: EQ moved to less air / more shimmer: band 1 286 Hz +0.2 → 6 kHz +2; high shelf 7.35k -1.7 → 10k -4.
  Engineer set gate -68 → -41 and comp thr -33 → -21 himself, fader ended +2.8. Engineer's "air" = breath; RTA can't
  separate breath from tone. Not confirmed by ear in the log. 2 kHz quiet scan still NOT done (cut still at 2.05k -2.5).
- **Eva ch8 (alto, added to CHANNELS.md)**: 448 Hz +3.5 → 306 Hz -2; 1.8k +2.2 → +1; 4.1k -3.5 → -1.5; 9k shelf +6 → +3;
  comp attack 3 → 10 ms, release 11 → ~68 ms; gate -64 → -40. Engineer: "more sensible." Not heard singing after.
  Engineer's fader -2.4 → -1.3. Trim held (0 dB): she reads ~-25 dB singing, 8 dB under the vocal floor.
- **OPEN, Eva routing**: still `st=1` AND Voices on with send level -inf at end of night, on Aux DCA, not Vox. Unlike other
  backing vocals. Could be a double path to mains, or direct-only and missing the stream. Verify at the desk. Band-playing bleed unmeasured.
- **Lesson — silent scans**: I called -51 dB silent vs -25 dB singing a "healthy 26 dB gap"; nobody was playing, so it said
  nothing about bleed (engineer caught it). Ask whether the band is playing before reading a silent scan. Open-mic bleed was ~-27 dB on ch10.
- **Lesson — scans during use**: engineer moved selection mid-scan thinking I was done (that scan discarded), and the flute stopped
  mid-scan twice (killed). Say when a scan starts AND ends.
- Tooling: `query.py` can't read `/ch/NN/eq/N/type` or print dynamics via `--dynamics`; raw OSC worked. `diff_sessions.py` doesn't
  report comp attack/release or gate threshold changes. Moving an EQ freq >0.34 raw must be split across two batches.

## 2026-10-11 — x32-board: bass hiss (engineer fixed at the desk).

- **Bass ch31 hiss "this morning"** — source noise (ground lift did nothing). Board unchanged since 10-07
  except gate threshold raised (-55 → -48 dB, engineer). Engineer fixed it by EQ: 4.2 kHz 0 → **-5.3 dB**
  (re-instating roughly the cut that the 10-07 "brighter" request flattened — that cut was masking hiss).
  **CORRECTION (end-of-session diff): the band also MOVED 4.2 kHz → 2.1 kHz — the cut is -5.2 dB @ 2.1 kHz.**
  I misconverted the readback (raw 0.675 = 2.1 kHz) and told the engineer "4.2 kHz". Always convert freq
  raw with `20*1000**raw` before reporting. Also 249 Hz -6.0 → -3.8 dB. Lesson: when a "brighter" request removes a top cut on a
  fuzzed DI source (Ultimo raises the noise floor), warn that it may expose hiss.
- **Capture `preamp.gain` is actually `/ch/NN/preamp/trim`** (digital trim, raw 0-1 = -18..+18 dB), NOT the
  headamp gain. I converted it as -12..+60 and told the engineer Tammy's gain was maxed at +60 (also the
  10-07 "preamp at max +60" note — same misread). Engineer: her gain is 36; her TRIM is +18 (maxed).
  Headamp gain is not captured at all. Convert trim as `raw*36-18`.
- **Main LR RTA works**: one-off script pointing `subscribe_rta(71)` (selidx/rtasource 70) returned a
  full-mix spectrum (bass lows + cymbal highs). Validator reports valid:false (no /meters/0 slot for main)
  — expected, ignore. Above 1k the mix was smooth (1-4.6k within ~3 dB, no 2 kHz bump, steep fall above
  11k: -30 to -40 dB re peak). rta_listen.py only accepts ch 1-32 — a `--main` mode is a worthwhile add.
- **Claude applied ZERO changes this session.** RTA audit + feedback-risk list delivered; engineer ran out of
  time to act. Still-open proposals (re-derive from fresh RTA, don't reuse): main 13.2 kHz +2.2 → +1;
  piano high 258 → ~375 Hz cut; John 480 → ~330 Hz cut; Randy 7.3k +1 → 0; Tammy gate as ~15 dB
  expander; mute idle open mics (ch4/7/10/11-14 were unmuted with faders up and no signal mid-service).
  Room 2 kHz spike seen on quiet open mics (flute/Bart/hats/ride, +7-13 dB) but NOT in the main mix.
- **Engineer's live tweaks (07:40 → 11:54 diff)**: Voices bus +0.7 → +2.1 (again: engineer raises vocals);
  Main -0.9; bass fader +3.3 → -0.5; piano low/high +2.0/+1.4 (lid closed — consistent with his note);
  acoustic +1.2; e-guitar fader +1.6, 1.2k +2 → +3, comp thr -22.5 → -18; flute ch21 fader -1, band 3
  2.0k -2.5 → **2.6k -1.5** (moved AWAY from 2 kHz — opposite of my unapplied "deepen 2k" idea). **Engineer: low confidence in
  that call — REVISIT next session**: RTA ch21 while flute plays AND in a quiet moment; if the 2 kHz spike
  shows in the quiet read too, it's room re-entry (ring risk) → cut belongs back at 2k;
  Tammy comp thr -13.5 → -8 (less compression); JEN! ch4 thr -29 → -25; Brian 10k -5.5 → -7.5, comp
  thr -25 → -28, fader -0.7; Announcement/Aux faders down. All channels muted at capture (post-service).
- **Scene RE-SAVED by engineer 2026-10-11** — the 10-07 channel move is now in the saved scene (closes that item).
- Boot: sandbox blocks OSC (UDP to 192.168.0.222) — "Operation not permitted" = run unsandboxed.
- Levels (20 s window, verdict ok): piano high/low ~7/5 dB over instrument range, bass ~5 dB over.
  **I called the piano "loudest on the board" — wrong.** Engineer: drums are loudest in the room; piano
  lid was CLOSED so the mics need more help. Channel meters = how hard the PA works per source, NOT
  acoustic loudness. Hot piano meter + lid closed is expected — don't flag it or cut it on meters alone.
  (Also tempers the 08-26 "piano was the real muddle" read — ask lid state first.) Bart/John ~5 dB under vocal floor. Duplicate labels: "JEN!" ch4+ch8, "Flute-Jen" ch10+ch21.

## 2026-10-07 — x32-board: vocals buried when loud (fixed), instrument tone, ch move. All kept.

- **Boot**: laptop was on the wrong Wi-Fi (128.0.x, no route to 192.168.0.222) — capture "None after 3
  retries" on every query = check the network before suspecting the desk.
- **Vocals buried only in loud passages** (same complaint as 08-26): vocal comps still 3:1, mgain 0,
  3 ms attack. Applied: attack 3→10 ms on Tammy/Randy/John/Sara/Bart; thresholds +3 dB on Randy
  (-17→-14), John (-23→-20), Sara (-22.5→-19.5), Bart (-18.5→-15.5); Voices bus comp -23→-20 (bus05/06
  are linked — writing 05 moves 06; the 06 batch item is refused as an old_value mismatch, expected).
  Engineer: "more balanced." Makeup gain still 0 everywhere — not needed this time.
- **Vocal EQ was all cuts in 1-4 kHz, no presence anywhere.** RTA-driven: Randy low-mid cut 352→304 Hz,
  3.9k -1 → 2.7k +1.5; Sara low-mid cut 390→326 Hz, 4.4k -3 → -1.5; John 480 Hz 0 → -2, 7.6k -1 → 0
  (his 2 kHz ceiling cut is real — kept). Tammy fine (presence already her strongest band). Bart never
  read (too quiet every scan) — still unscanned.
- **Acoustic gtr "too sharp, no body"**: 125 Hz -3.8 → -0.5, 7.1k +2 → -1, comp attack 45 → 10 ms (two
  rounds; engineer asked "half again more"). Kept 296 Hz room cut. Engineer then raised fader +3 dB.
- **Bass "brighter"**: 805 Hz -1.5 → +3, 4.2k -4.5 → 0 (two rounds). Engineer set fader to unity.
- **e-guitar "too bright, too quiet, want the rich part"**: 4.9k +3.2 → -1.5, band 3 2.4k -2 → 1.2k +2,
  band 2 repurposed 463 Hz -4.5 → 2.5 kHz +1.5 (attack back, no free band). Engineer: "much better."
- **Feedback "way up high" in quiet moments — NOT resolved.** Flute ch21 (open condenser, gate
  never closed at -68 dB, highest fader) gated: I set -35 dB, engineer settled at **-41.5 dB**; quiet
  scan reads -92 dB = mic out of the loop. 14.1 kHz peak seen earlier was cymbal bleed. Piano mics
  quiet-scan: no ring (spread noise ~-55 dB). Remaining suspects: **Tammy** (preamp at max +60 dB,
  exciter +14) and **main bus +2.2 dB @ 13.2 kHz**. Scanner limit: `rta_listen.py` drops bins below
  -60 dB (`MIN_SIGNAL_THRESHOLD`) so quiet-room scans read all-zero — a ring-hunt mode (~-90 dB
  floor, short scan) was offered, not built. Quiet windows are short; a 15 s scan missed two of them.
- Engineer refused nothing; declined a blind piano notch (my call — explained, engineer agreed).
- **Channel move**: 15/16 (JEN!, Eva) → 8/9, old 8-14 → 10-16, via new `scripts/move_channels.py`
  (all 288 nodes verified). P16 11 and 14 tap channel direct outs by number — re-pointed (see
  TECHNICAL.md). Backup `captures/chmove_backup_2026-10-07_193719.json`. Engineer's saved scene is
  PRE-move — must be re-saved or a recall reverts the layout. Captures before 19:37 use old numbering.
- Open: Bart EQ scan; piano-low cut 390 → 264 Hz (proposed, not applied); ch21 flute livestream send
  goes to Pres, not Acoustic; Voices exciter FX8 timbre +2 → +5 held in reserve.

## 2026-09-30 — x32-board: bass / e-guitar / acoustic RTA-driven EQ. All kept.

- **Bass (ch31)**: RTA = energy 60-95 Hz only, nothing above ~500 Hz; EQ was all four bands cut. Lifted
  805 Hz -4.0 → -1.5 dB (growl/definition); kept 95 Hz and 249 Hz cuts (room). Kept.
- **e-guitar (ch32)**: RTA bottom-heavy (peaks 93/123 Hz, on top of bass fundamentals 81/93) + buildup
  ~462 Hz. HPF 97 → 120 Hz; band-2 cut moved 611 → ~465 Hz, depth unchanged. Kept.
- **Acust Guitar (ch20)**: RTA buildup 304 Hz. Band 2 390 Hz -2 → 300 Hz -4 dB; trim 0 → -2 dB. Engineer
  then raised fader -6.3 → -3.2 dB. Kept.
- Label note: engineer said "front guitar" for Acust Guitar (ch20) — no channel carries that label; ask.
- Tooling: `query.py <address>` returns "Address not found" for `/ch/NN/preamp/hpf` and `/preamp/trim`
  (writes work; read back via `--dynamics` or a fresh capture).

## 2026-08-26 — Livestream "tinny" was a DUPLICATE SIGNAL PATH: Main LR was feeding the Cam matrices. FIXED.

**Symptom:** engineer reported the livestream sounded tinny, and later "like there's a duplicate signal."
Both were the same root cause.

**Root cause:** `/main/st/mix/03` and `/main/st/mix/04` (Main LR → Cam L / Cam R) were **ON at +5.0 dB**,
on top of a complete, separately-built bus mix (Tammy -2.2, drums -6.0, Voices -8.0, Acoustic -6.2,
Electronic -8.8, Ambiant -8.8, CamVerb -25.0). Main LR was 7-14 dB hotter than any bus, so:
- Nearly every source reached the stream **twice** — once via its group, once via Main LR. Only Ambiant
  and CamVerb were single-path (correctly kept off main).
- The two copies were **not identical**: the Main LR copy carries the house room-compensation EQ
  (-5.5 dB @ 121 Hz, -9.0 dB @ 317 Hz) **and** the main bus compressor (on, 1.5:1). So the copies
  differed in both EQ and dynamics, and diverged *with program level* — the moving, phasey quality.
- Net stream curve was roughly **-10.5 dB @ 300 Hz vs +1 to +2 dB above 2 kHz** — a ~12 dB tilt. Tinny.
The room needs those main-bus cuts; **the livestream has no room**, so it inherited all the correction
and none of the problem it corrects.

**Fix:** engineer pulled Main LR → mtx03/04 to **-inf**. Confirmed in the final capture. Bus mix now
stands alone, which is what the per-bus target table in VENUE.md was always written for.

**Provenance (asked and answered forensically):** **not an agent.**
- Across all 12 changelogs in project history, automation wrote `/main` exactly **once** ever (an EQ
  band gain, 2026-04-12). **Zero** matrix-send writes, in any session.
- From 2026-02-18 through 2026-08-02 — 81 captures — the send read **4.7 dB with `on=False`**. Parked
  but never passing.
- Tonight's **18:34** capture (14 min before the auto-awesome run began at 18:48) already read
  **5.0 dB, `on=True`**. It changed sometime in the 3-week gap after 2026-08-02.
- `on` flipped AND level moved 4.7→5.0 together; the surrounding 3-week diff shows only 37 changes
  (faders, 5 mutes, 2 renames, FX7) — ordinary board use, **not** a scene reload. Engineer's read:
  someone bumped it by accident.

**Follow-up:** the Cam matrices still carry **+3.0 dB @ 170 Hz** "inverse compensation" that existed to
undo the main-bus LF cut. With Main LR out of the path it is compensating for nothing — re-evaluate.

### AGENT OPERATING LESSON — do not read `level` on subgroup-tapped buses
Mid-audit I scanned channel→bus sends filtering on `level > 0.01` and concluded "**nothing** is feeding
Voices / Acoustic / Electronic / Tammy voice / Ambiant." **That was a false alarm.** Those buses use
on/off subgroup routing at unity (CHANNELS.md already says Acoustic/Electronic have "no adjustable send
levels"), and the sends are **pre-fader** — so `level` reads 0.0 / -inf while signal passes normally.
Engineer caught it immediately. **Rule: for group/subgroup buses, route off the `on` flag, never the
send level.** A "nothing is routed" verdict on a bus that shows real meter peaks is the tell.

Corollary the engineer supplied: because channel→group sends are **pre-fader**, tonight's FOH fader
moves (piano -4.5 dB, vocals down) **never reached the livestream**. FOH and stream balance are
decoupled at the fader.

### Vocal compressors: makeup gain was 0.0 on every vocal channel
Engineer's complaint: "when everyone plays loud, the voices get buried; they sound fine when quiet."
Diagnosis: all six vocal comps ran 3:1 with **`mgain = 0.0`** — Bart -11.4 dB, John -9.5 dB, Sara
-8.9 dB of gain reduction, none of it restored. The compressor removed the most level exactly when
singers pushed hardest, so it **widened** the gap instead of closing it. 30-min collector data confirmed
vocal *peaks* were healthy (-8 to -14 dB, in VENUE range) — the missing part was everything between
the peaks, which peak metering cannot show. Attack was 3 ms on all six, clamping consonants.

Engineer raised thresholds on 5 of 6 (Tammy -19→-13.5, John -28.5→-23, Sara -27→-22.5, Randy, Ryan)
— right direction, since with mgain=0 raising the threshold does recover loud-passage level. **Bart was
left at -29 dB** (worst case) and had his fader cut, so he went backwards. Makeup gain and attack were
not changed. **A +3 dB makeup change set for John/Sara/Bart plus Bart threshold →-20 was authored and
staged (`/tmp/agent_output_vocal-makeup.json`) but NEVER APPLIED** — session ended first. Re-derive
from a fresh capture next time; do not reuse the stale file.

Also note: tonight's metering worker lowered Tammy's and Randy's comp thresholds by 3 dB while mgain
was 0 — that *added* gain reduction with no restoration, i.e. slightly the wrong direction. **Metering
workers should check `mgain` before lowering a comp threshold.**

### What Claude changed vs what the engineer kept/adjusted
- **38 automated changes** (7 metering, 31 EQ). No faders, no `/main` writes.
- **Engineer kept**: the drum/kick comp attack changes, John's gate threshold, bass trim, and the
  channel-level low-mid cuts (piano low/high 200 Hz -3 dB, Voices bus 200 Hz, acoustic gtr 400 Hz,
  violin 460 Hz) — these targeted the "muddled" complaint at the source, which is the right place.
- **Engineer overrode master EQ**: after a congregation member said "muddled," engineer lifted Main LR
  497 Hz (-2.5→-0.2), 3.2 kHz (-3.8→-1.5) and 13.2 kHz (+1.3→+2.2). On review the 497 Hz lift was
  working *against* the mud complaint and was **restored to -2.5**. The 3.2 kHz lift was kept, leaving
  the documented ceiling-reflection cut 4 dB shy of VENUE.md's -5.5 dB design value — flagged, engineer's call.
- **Piano was the real "muddle"**: highest low+low-mid RTA energy on the board (ch18 #1, ch17 #4) and the
  loudest source all night (-5.2 / -5.6 dB collector peaks, above every vocal). Engineer cut it ~4.5 dB.
  Pattern to remember: **check source balance before reaching for master EQ.**
- **Balance drift to watch**: engineer took the Voices bus down 2.3 dB while bringing the drums bus up
  3.3 dB — a 5.6 dB swing against vocals in exactly the loud passages that were the complaint (FOH only,
  per the pre-fader note above).

### Data quality — best session on record
0 query failures on the 60s capture; meter-window gate `ok` (median only 2.6 dB below VENUE floors);
**RTA 17/17 channels valid, 0 silent**. Kick registered normally (-14.6 dB) after never registering in
the 2026-06-10 session. Per-channel RTA spectra verified distinct (bass low-only, hi-hats the only
source with brilliance) — no pinning.

### Open items
- **Ambiant +11.8 dB and CamVerb +11.2 dB over VENUE livestream targets.** Same two flagged in
  2026-06-10 across two passes — looks real, not program material. Upstream stage never ran tonight.
- **Acoustic bus L/R 15.5 dB apart** (-7.1 vs -22.6 collector peaks); Voices pair 7.4 dB apart. Some is
  panning, but the acoustic gap is worth a look.
- **`Bass → Voices bus` and `Brian → drums bus`** both show routing-on with level at -inf. Ambiguous
  from capture alone (see the subgroup lesson above) — verify at the desk.
- **FX7 amp sim drifted again** (par07 0.725→0.625, par08 0.4→0.55) — the 2026-06-14 restore was
  live-only and was never saved to the scene, as that entry predicted.
- **Ryan** (new vocalist, ch4) added to CHANNELS.md as **Tenor / 100-120 Hz HPF, unconfirmed** — voice
  type inferred from the engineer's own 110 Hz HPF setting. Confirm and correct.
- Auto-awesome pass 1 stopped after the EQ stage: **iterate loop and upstream stage never ran.**

## 2026-08-02 — Per-channel RTA source-switching CONFIRMED live. Open item from 2026-06-28 closed.

Scanned e-guitar (ch32) and bass (ch31) with both playing. Absolute band peaks are clearly distinct:

| band | e-guitar | bass |
|------|----------|------|
| sub | 0.00000 | 0.00118 |
| bass | 0.00295 | 0.00713 |
| low | 0.00881 | 0.00397 |
| low_mid | **0.01293** | 0.00194 |
| mid | **0.01191** | 0.00000 |
| upper_mid | 0.00511 | 0.00000 |

Bass peaks at 81/114/162 Hz with nothing above low_mid; guitar peaks at 247/495/753 Hz with real
upper_mid. Both `valid:true`. **The analyzer follows the channel it is pointed at** — the
`/-stat/selidx` + `/-stat/rtasource` pair the rewritten script sets does steer `/meters/15`.
Per-channel EQ is unblocked. The ONE-TIME confirm block has been deleted from the x32-board skill.

## 2026-08-02 — Gain staging read a lull as a board-wide gain problem. Gate added.

**Symptom:** The boot capture reported 11 gain issues — Randy/Jen/Bart/Kat "16–23dB below
average," no kick/snare/toms active at all — while the engineer confirmed the whole band was
playing the entire time. Presented that as fact, including a bogus "the rest of the kit isn't
miked" conclusion. Engineer caught it.

**The meter parser is fine.** Raw `/meters/0` inspected live during the complaint: 70 LE float32,
one value per channel at index N−1 (the 2026-06-14 stride fix holds), every playing channel showing
healthy 0.05–0.33. Confirmed the request loop is healthy too — 50 blobs per 5s window, 0 dropped,
three consecutive runs consistent. **Nothing is wrong with the code that reads meters.**

**Root cause is a sampling + reference problem, two parts:**
1. `--duration` only meters for that many seconds at the *end* of a multi-minute capture. The
   default was **5 seconds**. A 5s peak-hold window that lands between songs, on a soft passage, or
   on a count-in sees near-silence, and there is no second look.
2. `analyze_gain_staging()` compares each channel to **the average of the other channels in the
   same window** — purely self-referential. In a lull every peak is tiny, the average is tiny with
   them, and the ratios still look "normal," so whatever was loudest (sustained sources — Tammy,
   bass) gets flagged "14dB hot" and everything else "needs more preamp gain." **The analysis can
   never detect that its own input was garbage.** Transient sources suffer worst: drums read
   0.0002–0.001 in the bad window vs 0.13 for kick minutes later, which is what erased the kit.

Proof, same band, ~5 min apart: 08:39 capture read a median **31dB below** the VENUE.md target
floors; the 08:44 capture read **0.7dB above**. Same room, same players, same code.

**Fixed in `scripts/session_capture.py`:**
- New `check_meter_window()` — the missing *absolute* reference. Classifies each active channel,
  compares its peak to its group's target floor parsed from the VENUE.md Metering Targets table,
  and takes the median deficit. Over `METER_WINDOW_SUSPECT_DB` (12dB) → verdict `suspect`.
  Separation between the two captures above was 31dB vs −0.7dB, so the threshold is not marginal.
- Verdict lands in `analysis.meter_window`, stamps `analysis.gain_staging.untrustworthy`, and
  prints a loud stderr banner. Degrades to `unknown` (never a false "ok") if VENUE.md targets are
  missing or no targeted channel had signal.
- **Default `--duration` 5 → 20s.**

Closes the open TODO from 2026-06-10 ("consider a signal-level gate in session_capture.py that
warns when peaks are ~30dB below targets").

**Operating lesson:** a quiet capture is ambiguous — it means "quiet window" OR "quiet board," and
gain-staging output alone cannot tell them apart. Never report channels as inactive or gain-starved
off one window without checking the window against absolute targets first. This is the metering
twin of the standing RTA rule ("a quiet board is not a broken RTA").

## 2026-06-28 — RTA "lock" was a wrong-bank parse bug. FIXED. (supersedes all 2026-06-24 RTA notes)

**Root cause, proven by raw-blob inspection on the live desk:** `scripts/rta_listen.py` was reading
the **wrong meter bank in the wrong format**. It subscribed to `/meters/4` and parsed it as 82 ×
float32. `/meters/4` is a **channel/bus LEVEL-METER bank, not a spectrum** — so the "frozen corrupt
template" (peaks pinned at bins 50/74/75 = ~1350 Hz + a duplicated 10.2/11.1 kHz pair, with b74==b75
exactly) was just always-hot meter slots and a stereo pair, not audio. That is the entire "lock."

**Therefore the whole 2026-06-24 entry below is WRONG and is retained only as history:** there was no
corrupt-lock, no subscription-pile-up corruption, no "second X32 client," and the cooldown/`--retry-
on-lock` remedy never did anything. Cooldowns appeared to "not clear" the lock because there was
nothing to clear — the parser produced the same phantom every time by construction.

**The real RTA** is `/meters/15`: int32 count (=50 words), then **100 signed int16** where
`value ÷ 256 = dB`. Parsed that way (→ linear amplitude) it yields a clean, believable spectrum. Bank
probe confirmed `/meters/0,4,13` are all level-meter banks (shared `[0.072, 0.211, …]` channel
prefix); only `/meters/15` is the 100-band analyzer.

**Fix applied to `scripts/rta_listen.py` (unit-tested offline against a captured `/meters/15` blob;
NOT yet live-verified end-to-end because that needs board writes):**
- `parse_rta_blob` → 100 × int16 (dB÷256) → linear; `NUM_RTA_BINS` 82→100; `bin_to_freq` uses N−1 so
  bin 99 = 20 kHz; `FREQUENCY_BANDS` and the hardcoded analysis bin ranges (mud/resonance/tilt/
  transient) all recomputed for 100 bins.
- subscribe/renew/parse use `/meters/15`; `_detect_lock` neutralized to a no-op; `_validate_data`'s
  lock branch replaced with an **honest source-select guard** (silent channel meter + live RTA →
  `valid:false`, "RTA source-select is not tracking this channel").

**Still OPEN — verify next session with signal (needs a live board write):** even on `/meters/15`,
the tap did not follow `/-stat/rtasource` in passive testing (two reads of the same channel differed
MORE than two different channels). The script now sets **both** `/-stat/selidx` and `/-stat/rtasource`
as a best guess, but **which one actually steers `/meters/15` is unconfirmed.** Confirm with a
bright-vs-low both-playing scan (see the one-time block in the x32-board skill). If it doesn't switch,
the remaining fix is the source-select address — block per-channel EQ until then.

Code follow-up: `.claude/commands/x32-auto-awesome/rta-gather.md` and any docs still describing the
"lock"/cooldown can be simplified; they're chasing a bug that no longer exists.

## TODO

### Open
1. **De-esser for Brian (ch9, speaking/headset) — deferred to a future session (2026-06-14).**
   Diagnosis done: sibilance energy peaks at **10–11 kHz** (his voice is very top-heavy, −23 dB
   slope). Engineer already (a) eased the heavy 5:1 comp and (b) moved his ~8 kHz EQ cut up to
   ~10 kHz — helped but not enough. A real de-esser is wanted. Blocker: **all 8 FX slots are in
   use**, and only FX1–4 can be channel inserts (bass Ultimo / CamVerb / AudVerb / Tammy exciter) —
   no free home for a de-esser without sacrificing one. No-slot stock alternative to try first:
   the channel **compressor sidechain key filter** keyed to ~6–9 kHz (ducks on the "s"; pumps the
   whole channel slightly). Decide between that vs. freeing an FX slot next session.

### Downgraded (was item 3 — do NOT just execute it)
- **session_capture.py plausible defaults → null refactor: shelved 2026-06-14.** Rationale: failures
  are rare post-Mar-2026 fix (0 in the 2026-06-14 session), `metadata.query_failures.count` is now
  always emitted so a clean capture is provable, and `control.py` pre-write verification + `query.py`
  nulls already backstop bad data reaching the board. The ~60-site refactor cascades into
  analyze/extract/diff math (null arithmetic) for marginal gain. Revisit ONLY if failure rates climb
  again — then do it with the downstream null-tolerance changes, not in isolation.

### Done 2026-06-14 (at the board)
- ✅ Restored FX7 amp sim: par07→0.725, par08→0.4. **Live-only** — the degraded 0.55/0.35 persist in
  the saved scene; re-save the scene to make it stick (engineer's call — not done by Claude).
- ✅ Live-verified pre-write verification (matching old_value applies; gross mismatch caught by
  static validation; subtle mismatch caught by the live pre-write read — the exact Sunday scenario).
- ✅ session_capture.py now always writes `metadata.query_failures` (even count 0).
- ✅ **Fixed the `/meters/0` channel-dropout bug** (ch9/19/20 reading 0 with signal). Root cause: the
  channel meter parser used a 2-values-per-channel stride; the blob is 1-per-channel. Confirmed live
  with the announcement on ch10 (speech tracked idx9, not the 2-per idx18), fixed the stride in
  common.py, re-captured → ch10 reads correctly. **All historical per-channel gain-staging levels
  except ch1 were mis-attributed** — don't trust pre-2026-06-14 capture channel peaks. Detail in
  TECHNICAL.md. (Earlier "parser is fine, it's a tap-point issue" conclusion was wrong — it had
  trusted the bad parser's own labels; isolating one known channel exposed it.)

*Wiped 2026-03-15: All prior entries (2026-02-25 through 2026-03-15) were recorded with a buggy capture script that produced corrupted EQ/parameter readbacks. Patterns derived from that data are unreliable. Fresh start with fixed capture script.*

## Known issues (carried forward, verified independently of capture data)
- **FX1 (bass Ultimo) insert on ch31**: `/ch/31/insert/on` query consistently returns 0 when insert is actually on. Known false readback — do NOT flag in sessions.
- **bus01 "2 TmyInst"**: In-ear monitor bus. Not relevant to mix.
- **RTA requires `/-prefs/rta/mode=1` AND `/-stat/rtasource=channel-1`**: Two separate gotchas, both needed. (1) Without `/-prefs/rta/mode=1`, `/meters/4` returns stale/default data. (2) The active RTA tap is driven by `/-stat/rtasource` (0-indexed: ch26 → value 25), NOT by `/-prefs/rta/source`. The `prefs` address is just the UI dropdown — the desk happily stores writes there but never reads from it. Symptom of the prefs mistake: every channel's RTA looks like Main L (or whatever the desk was last looking at). Mode-only fix landed 2026-04-12; the source-address fix landed 2026-05-24 after the prefs-vs-stat confusion was caught empirically (writing to `/-prefs/rta/source` while reading back `/-stat/rtasource` showed they don't track). `subscribe_rta()` sets both, and the re-subscribe loop re-asserts `/-stat/rtasource` every 100ms so a stray tap on the desk's RTA picker can't silently steal the source. **⚠️ 2026-06-24: that 100 ms re-`/batchsubscribe` loop is now the prime SUSPECT for the RTA "lock" (corrupt/frozen `/meters/4`), not a protection — see the 2026-06-24 entry. Source re-assertion via `/renew` would be gentler. Don't trust this bullet's "can't steal the source" framing; the source-pointer reads turned out not to drive `/meters/4` once locked.**
- **RTA blob format is LE float32**: 4-byte LE int32 count (82) + 82 LE float32 values (0.0-1.0). NOT big-endian int16. The original BE int16 parser produced plausible-looking but wrong data by misinterpreting float bytes as integers.
- **EQ without RTA makes things worse**: 2026-04-12 session applied uniform -3 to -4.5dB cuts at 2.1kHz on every channel without per-channel data. Engineer had to revert most of them. Rule: if RTA data is unavailable, skip EQ agents entirely — metering-only changes are safe.
- **"RTA is pinned by a second X32 client" is a MYTH (corrected 2026-06-24)**: fresh RTA works. When it *does* lock, the cause is SELF-INFLICTED — hammering the desk with rapid piled-up `/meters/4` subscriptions — NOT another controller. Proven live with no other software running and nobody at the desk. Remedy is a cooldown, not closing phantom apps. Also: never declare a problem by comparing normalized peak frequencies, and never from a silent channel. See the 2026-06-24 entry.

## 2026-06-24

### RTA confirmed working — "pinned/blocked" verdicts were a broken-diagnostic artifact
Engineer flagged that the last few sessions wrongly claimed RTA was unavailable. Investigated with bass (ch31) as the test channel. **RTA returns real, valid, per-channel data** — bass came back `valid:true`, 109 samples, energy concentrated at 84/108/250 Hz with nothing above (textbook bass DI). Piano low, scanned the same way, showed distinct `presence`+`brilliance` energy the bass lacks. The tap demonstrably follows `/-stat/rtasource`; nothing was pinned.

**Root cause of the false alarms:** the board skill's pin sanity-check compared each channel's *normalized peak-frequency list* (`peaks[].freq_hz`, scaled to that channel's own loudest bin). When a comparator channel is **silent** (not being played), its normalized peaks are just noise-floor artifacts and **coincidentally match any other channel's** — here a silent hi-hat (peak_meter 0.0012) returned the same 250/108/84/77 Hz labels as the active bass, which reads as "identical spectra → pinned." It was never pinned; the hats just weren't playing. Past instances picked a silent channel as a comparator and condemned a working RTA, then skipped all EQ for the session.

**Correct pin check (now in the skill):**
- Only run it when an EQ tweak is actually requested, using **two channels that BOTH currently have signal** (`peak_meter` > ~0.02; near 0.001 = silent, not pinned) and that should differ spectrally (low source vs. bright source).
- Compare **absolute band energy** (`bands[*].peak`, raw 0.0–1.0), NOT peak-frequency labels. Healthy = bright channel has `presence`/`brilliance` the low channel lacks. Pinned = two channels with *different* `peak_meter` but *identical absolute spectra* — the only thing that warrants stopping.
- A quiet/pre-service board is NOT a broken RTA. Don't pin-check off silence at boot.

Decisive numbers from the session (absolute band peaks): Bass low_mid 0.0103 / presence 0 / brilliance 0; Piano low presence 0.0026 / brilliance 0.0015; Hi-hats (silent) all ~0.0014. Distinct absolute spectra = tap is switching correctly.

### Then we reproduced the REAL bug — and it is self-inflicted, not a second X32 client
Continuing the same session, after applying bass EQ and doing a multi-channel disambiguation scan (Randy ch2, Tammy-Guitar ch19 [silent], Acust-Guitar ch20 in a tight loop), the RTA **locked**: a silent bass (ch31, `peak_meter`=0) and the playing piano (ch17) returned **identical** bright spectra. Engineer confirmed: **no other software running, nobody at the desk, only my own OSC actions touched the board.** So the long-standing "another X32 controller pinned `/-stat/rtasource`" explanation in these docs is **wrong** — that was the misdiagnosis that made past sessions give up on RTA.

**What was verified (empirically, this session):**
- The lock ignores **every** source pointer: setting `/-stat/rtasource`, `/-prefs/rta/source`, `/-stat/selidx`, clearing solo, and toggling `/-prefs/rta/mode` 0→1 all left the same fixed spectrum. (`/-prefs/rta/source` happened to read 16 = ch17 piano = the one thing playing, which is a coincidence of what I'd last set, not the driver.)
- The locked blob is **structurally corrupt**, not channel audio: 82 bins in correct LE-float32 format, but ~40 of them pinned to exactly `0.0000` wedged between strong bins, 250 Hz (bin 30) always dead, and a fixed peak template (1350 Hz, 10.2/11.1 kHz — bins 50/74/75, with 74==75 exactly). A real spectrum never looks like this.
- Magnitude jumped ~50× vs the startup scans (0.01 range → 0.5 range) and stopped tracking the source.
- A ~18 s quiet cooldown changed the **levels** (bass total 5.5 vs piano 1.7) but not the locked **shape**, and the silent bass even read *louder* than the playing piano — still wrong.

**Leading mechanism (high confidence, exact slot-vs-parser detail not yet isolated):** meter-subscription pile-up. `rta_listen` opens a fresh UDP socket per invocation and re-`/batchsubscribe`s `/meters/4` + `/meters/0` every 100 ms; many runs in quick succession (or one all-channels loop) corrupt/saturate the X32 meter feed until it emits a locked, broken blob. The **first** scan of a fresh session is reliable; reliability degrades under scan load. This exactly matches the historical pattern where the auto-awesome `rta-gather` worker (scans ALL channels back-to-back) "found RTA pinned."

**Operational fix (now in the board skill):** scan sparingly (one channel, only when needed); on a suspected lock, **cool down ~15–20 s with zero traffic, then do ONE clean scan** — do not pile on more subscriptions or blame external software. Detect a lock by absolute magnitudes (silent channel reading loud, or identical spectra across distinct sources), never by normalized peak Hz.

**Code follow-ups (NOT yet done — band stopped playing before they could be tested live):**
1. `scripts/rta_listen.py`: reuse a single persistent socket across scans; replace the 100 ms re-`/batchsubscribe` with `/renew <alias>`; explicitly `/unsubscribe` (or let one connection's subs lapse) before the next scan. Add a cooldown/backoff between consecutive channel scans.
2. `scripts/rta_listen.py` `_validate_data()`: catch the lock signature — N bins exactly 0.0 between strong bins, or a silent `peak_meter` with a loud RTA blob → mark `valid:false` with note "RTA feed corrupt — cool down and rescan" (and stop printing the misleading "check for a second X32 client" hint).
3. `.claude/commands/x32-auto-awesome/rta-gather.md`: the all-channels back-to-back loop is the prime trigger — space scans out, reuse one connection, and treat a lock as "cool down + retry," not "abort, RTA unavailable."
These need a live board with signal to verify; do them at the start of the next session before any heavy scanning.

## 2026-06-10

First full auto-awesome session (orchestrator/worker architecture). 147 automated changes over 2 passes (18 metering, 102 EQ, 27 upstream). Per-channel RTA verified distinct (0 identical pairs of 120; clone-spectra bug confirmed fixed).

### Oscillation/creep — main lesson
- **Fresh workers re-push the same params every iteration.** FX7 amp sim Low climbed 0.45→0.55→0.65→0.72 over 3 iters; pass 2 vocal EQ bands ping-ponged ±1 step (JEN band 3 round-tripped exactly back to start). Orchestrator changelog repeat-check caught both; channel iteration stopped early both passes. **Workers need an anti-creep rule: do not re-adjust a param the changelog shows was already moved the same direction this session.**
- **FX7 "engineer override" was a worker hallucination (corrected 2026-06-10 post-session).**
  Transcript forensics: the engineer never touched the amp sim, and 0.5 never existed on the board
  (four consecutive captures read 0.725). The iter-6 instruments-eq worker's extract showed the true
  value (`"7": 0.725`) but it wrote `old_value: 0.5` in its output anyway — fabricated. Its
  "+0.05 nudge" to 0.55 was really a −0.175 cut; that's why the guitar lost clarity at the end.
  Lesson: never infer engineer intent from old-value discontinuities — verify against captures or a
  live read first. control.py --batch now pre-write-verifies every command against the live board
  and refuses old_value mismatches, so a fabricated old value can no longer reach the mixer.
- **Livestream sends chase program material**: pass 1 raised Voices→Cam send, pass 2 cut it below origin (different songs, same targets). Ambient/CamVerb cuts were consistent both passes (likely real). Calibrate VENUE.md livestream targets from an actual stream recording before trusting another upstream pass.

### What Claude changed vs what engineer kept/adjusted
- **Kept**: bass + e-guitar comp threshold raises; Jen comp release 390ms; FX5 drums slower attack; FX2 CamVerb hi-cut; FX4 Tammy exciter timbre +12.5; John gate enable + HPF 153→89Hz; tom 805Hz mud cuts and 3.9kHz ceiling-zone band-4 cuts; snare/hi-hat/bass EQ reshaping; KB band-3 flip +2.5→-3.8dB.
- **Engineer fader moves after automation** (workers never touch faders): Tammy +1.5, Kat +2.0, e-guitar +6.2, Voices bus +1.2 up; Bass -5.2, KB-L/R -3.5, Piano high -4.1, Snare -1.2 down. Pattern repeat: engineer raises vocals/Voices (Claude underestimates vocal level in this room).
- **Engineer preamp gain moves** (workers only touch trim): Randy/Kat/High Tom up, KB-L/R 0.500→0.306 down (KB was flagged hot all session — engineer fixed at the gain stage), Bass down.
- **Engineer raised piano comp thresholds** (less compression) — automation never touched piano dynamics.

### Data quality notes
- ch09 John (speaking headset) and ch21 Violin RTA invalid in every splice (peak meter 0 while RTA shows signal) — they got no EQ analysis all session. Investigate the mismatch.
- Kick ch26 never registered active in any capture window; excluded from drum worker lists all session. Verify mic/gate next time.
- Two captures landed in practice lulls (near-silent). Orchestrator caught and re-captured both. Consider a signal-level gate in session_capture.py that warns when peaks are ~30dB below targets. **DONE 2026-08-02 — see the top entry; this exact failure bit us again first.**

## 2026-03-25
- No automation applied — session cut short before editor ran.
- **Ch21 Flute-Jen feedback fix**: Engineer raised HPF 200→262Hz and flattened 3.6kHz boost (+3.2→+0.2dB). Reverb send reduction (suggested at -1.0dB) was NOT needed — HPF + killing the presence boost was sufficient. Pattern: for condenser feedback, prioritize cutting EQ boosts in the 2-5kHz ceiling reflection zone before reducing reverb sends.
- **Ch32 e-guitar**: Engineer deepened 202Hz cut (-2.3→-4.5dB) independently.
- **Ch31 labeled "Front Guitar"** with FX1 Ultimo insert — previously documented as bass channel. Label may have changed or channel repurposed. Verify next session.

## 2026-04-12

### What Claude changed vs what engineer kept/adjusted
- **Tammy EQ**: Claude cut -4.5dB at 2.1kHz. Engineer moved band to 3.9kHz at -2.5dB instead — different frequency, different purpose. Also deepened 3.0kHz cut from -1.5 to -2.3dB. Pattern: engineer targets ceiling reflection zone (3-4kHz) more precisely.
- **Systemic 2.1kHz cuts**: Claude applied uniform -3 to -4.5dB at 2.1kHz on every channel without RTA data. Engineer reverted nearly all of them, restoring original frequencies and gains. Only kept direction (not depth) on toms (flattened +2dB boosts to 0dB).
- **Keyboard (KB-Left/Right)**: Claude cut -3dB at 2.1kHz. Engineer moved to 3.6kHz at +3.5dB — a presence boost, complete opposite. Keyboards struggle to cut through in this mix (documented issue).
- **E-guitar**: Claude cut across the board. Engineer completely reworked all 4 bands: -1dB at 189Hz, -3.2dB at 448Hz, +2dB at 1.4kHz, +1.3dB at 5.6kHz. This is expert shaping — low cut, mid scoop, presence + air boost.
- **Flute-Jen**: Engineer raised fader 3.6→5.0dB (buried), moved air boost from 11.5kHz to 7.3kHz and increased from +1 to +2.5dB.
- **Piano high**: Engineer flipped 2.3kHz from -1dB cut to +1dB boost.
- **Hi-hats**: Engineer dropped fader from +1.4 to -3.2dB (4.6dB cut). Claude's trim and HPF changes kept.
- **Brian (speaking)**: Engineer raised fader +2dB and restored original +3dB at 2.1kHz (was always there, not a resonance issue for this channel).
- **Voices bus**: Engineer pulled fader from +1.6 to +0.5dB.
- **Drums bus**: Engineer pulled fader from -0.3 to -2.4dB.
- **Randy compressor**: Engineer lowered threshold (more compression). Claude's trim boost kept.
- **Bass compressor**: Engineer raised threshold (less compression). Claude's HPF-off and 98Hz cut kept.
- **Main bus**: Engineer flattened 1.8kHz +1.3dB boost to 0dB, slightly raised 121Hz shelf cut.
- **Metering changes kept**: Trim boosts (Randy, John, Kat), trim cuts (hi-hats, ride, e-guitar), HPF changes (overheads 140→120Hz, high tom 97→75Hz, bass HPF off) — all kept.
- **Reverb changes kept**: AudVerb shorter/damper, CamVerb warmer — all kept.
- **FX changes kept**: FX5 Ultimo faster release, FX7 amp sim reduced buzz — kept.
- **Livestream sends**: All 3dB step-downs kept.

### Observations
- **No EQ without RTA**: Uniform cuts without frequency data caused more damage than they fixed. Metering-only changes (trim, gates, HPF) were safe and helpful. Rule added to skill: block EQ agents when RTA unavailable.
- **RTA was broken due to `/-prefs/rta/mode=0`**: Fixed by setting mode=1 in subscribe_rta(). Per-channel RTA confirmed working with LE float32 format.
- **Engineer's EQ is surgical**: Band-specific frequencies and gains tailored to each instrument. Automation should support this, not override it with blanket rules.

## 2026-03-29

### What Claude changed vs what engineer kept/adjusted
- **Voices bus fader**: Claude left at -0.9dB after enabling bus compressor and cutting 2kHz across all vocals. Engineer raised to +4.1dB. Pattern: systemic resonance cuts across multiple channels need compensating level increase.
- **AudVerb fader**: Claude left at +0.5dB. Engineer pulled to -6.9dB. Pattern: Claude underestimates how reverberant the room already is — be more aggressive reducing FOH reverb.
- **Main fader**: Engineer raised +0.3→+2.4dB. EQ cuts across the board reduced overall level.
- **Ch31 Front Guitar**: Claude treated as bass (wrong — it's acoustic guitar). Engineer corrected. **RESOLVED: ch31 IS an acoustic guitar. Labels are always authoritative. FX1 Ultimo on ch31 is a routing anomaly — do not reclassify.**
- **FX6 Precision Limiter**: Claude changed params thinking it was on drums bus. **It's on the MAINS.** Capture script doesn't read main bus insert — blind spot. Changes partially reverted. Engineer uncertain if plugin is even active/inserted.
- **FX5 Ultimo output**: 0.1→0.5. Engineer kept — original was likely accidental/legacy.
- **Flute fader**: Engineer raised -0.6→+3.6dB (buried). Agents didn't touch faders.
- **E-guitar fader**: Engineer raised -4.1→+4.2dB (new arrival, needed boost).
- **Sara**: Engineer fixed double-routing (was going to both Voices bus and Tammy voice bus).

### Observations
- **2kHz ceiling resonance is systemic**: RTA confirmed +7-10dB at 2-2.1kHz on nearly every channel. Vaulted wood ceiling. Both channel-level cuts and Voices bus group cut applied.
- **Muted channels are still in scope**: When polishing for next service, agents should evaluate settings against meter collector peaks regardless of mute state.
- **Tom compressor attacks are intentionally slow**: Slower attack = more punch. Not a problem.
- **Drums bus L/R imbalance is intentional**: Hi-hats overhead positioned for crash capture, turned down.
- **Acoustic guitars have no CamVerb send**: ch20/ch31 at -inf to CamVerb. Appears intentional.
- **FX5 is stereo**: Covers both L and R of the drums bus pair. FX6 is NOT on the drums bus.
