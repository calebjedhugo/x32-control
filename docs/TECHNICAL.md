# Technical Notes (Developer Reference)

## Vendored Library

The `behringer_mixer` library is vendored at `lib/behringer_mixer/` (copied from the pip package). This gives us permanent control over the source — no pip overwrites.

**Key modification (Mar 2026):** Per-address response matching in `mixer_base.py`. The upstream library stores all OSC responses in a single global buffer (`_info_response`), discarding the response address. When queries fire in rapid succession, responses arrive out of order and get attributed to the wrong query. The fix adds `_pending_queries` / `_matched_responses` dicts so each `query()` call waits for its specific address response via `asyncio.Event`. This eliminated the 46% individual query failure rate that was the root cause of false EQ changes, compressor-reported-disabled, and other data bugs in CORRECTIONS.md.

The `send()` method is unchanged — still used for fire-and-forget commands (`/xremote`, `set_value`).

## Library Limitations

The library has limitations:
- `state()` only returns fader, on/off, name, color - not EQ/dynamics/FX
- `set_value()` silently fails for addresses not in its internal mapping

**Workarounds applied:**
- `common.py` - `reliable_query()` uses `mixer.query()` directly with retries
- `query.py` - EQ, dynamics, FX queries use `reliable_query()` instead of `state.get()`
- `control.py` - Uses `mixer.send()` directly instead of `mixer.set_value()`

## OSC Address Notes

- Zero-padded channels required: `/ch/08/`, not `/ch/8/`
- First query after connection often returns None; `reliable_query()` handles this with retries
- FX parameters have internal scaling (e.g., 0.65 → 0.646). Need nudge >= 0.05 to register
- Bus/matrix parameters respond slower than channels; use 8+ retries with 0.25s delay
- Matrix faders: direct `query()` is unreliable for readback after send; use `state()` instead (`/mtx/N/mix_fader`)
- Send levels (`/ch/XX/mix/YY/level`): initial query works but readback after send is unreliable

## Value Conversions

### Compressor Ratio
X32 returns index into array, not actual ratio:
```
Index: 0    1    2   3   4   5  6  7  8   9  10   11
Ratio: 1.1  1.3  1.5  2  2.5  3  4  5  7  10  20  100
```
Use `ratio_index_to_value()` / `ratio_value_to_index()` in common.py.

### Compressor Knee
Stepped parameter, index 0-5. Sending intermediate floats gets snapped:
```
Index: 0    1    2    3    4    5
Float: 0.0  0.2  0.4  0.6  0.8  1.0
```
Send integer 0-5 or exact float values. **Verified 2026-02-15**.

### Compressor Mix / Makeup Gain
Quantized — nudge of 0.01 is too small. Use 0.05+ for mix, 0.1+ for mgain.

### HPF Frequency
- Address: `/ch/XX/preamp/hpf` (frequency), `/ch/XX/preamp/hpon` (on/off)
- Value 0.0-1.0 maps logarithmically to 20-400Hz
- Use `hpf_value_to_hz()` in common.py

### Phantom Power (48V)
- **NOT at** `/ch/XX/preamp/48v` (does not respond)
- Phantom lives on the headamp, indexed by physical input
- Get channel's physical input: `/ch/XX/config/source` (returns 0-31 for local inputs)
- Query phantom: `/headamp/NNN/phantom` where NNN = source value, zero-padded to 3 digits
- Example: ch17 source=9 → `/headamp/009/phantom`

### Insert Selector
- Address: `/ch/XX/insert/sel`
- Value 0-7 maps to FX1-4 in pairs (L/R):
```
sel: 0  1  2  3  4  5  6  7
FX:  1  1  2  2  3  3  4  4
```
- Formula: `fx_slot = (insert_sel // 2) + 1`

## Routing OSC Addresses

**Verified 2026-02-15**. These addresses control signal routing.

### Channel → Main LR
- `/ch/XX/mix/st` — 1=routes to main LR, 0=does not
- Subgroup channels (drums, some vocals) set st=0 and route only via bus sends

### Bus → Main LR
- `/bus/XX/mix/st` — 1=bus feeds main LR, 0=does not
- Subgroup buses (09 Vocal, 10 Acoustic, 12 Drums, 13 Electronic) all have st=0

### Bus → Matrix Sends
- `/bus/XX/mix/YY/level` — send level from bus XX to matrix YY (1-6)
- `/bus/XX/mix/YY/on` — send on/off
- **All bus→matrix sends are PRE-FADER.** Bus faders (`/bus/XX/mix/fader`) do NOT affect matrix output. Only the send level (`/bus/XX/mix/YY/level`) controls what reaches the matrix.

### Main → Matrix Sends
- `/main/st/mix/YY/level` — send level from main to matrix YY
- `/main/st/mix/YY/on` — send on/off

### Matrix Outputs (1-6)
- `/mtx/XX/mix/fader` — matrix output fader
- `/mtx/XX/eq/N/f|g|q` — 6-band EQ (same as buses)
- `/mtx/XX/dyn/on|thr` — compressor
- `/mtx/XX/insert/on|sel` — insert routing
- `/mtx/XX/config/name` — matrix name

### Current Matrix Map
```
mtx01: Mono House (fed from main)
mtx02: Foyer
mtx03: Cam L (livestream left)
mtx04: Cam R (livestream right)
mtx05: Assisted Listening (inactive, ignore)
mtx06: Computer
```

### Moving channel strips (`scripts/move_channels.py`, added 2026-10-07)
- Copies whole strips via the X32 node format (`/node` read, `/` write), backs up first, verifies every node, `--restore <backup>` reverts.
- **P16 (personal monitor) outputs tap channel DIRECT OUTS by number** (`/outputs/p16/NN/src`, 26 = ch1 ... 57 = ch32) — they do NOT follow a moved strip. The script re-points them; anything else moving channels must too.
- Stereo links (`/config/chlink`) are by pair position — only kept when both halves move together to an odd/even pair.

## DCA Groups

### Reading DCA Settings
- `/dca/N/config/name` — DCA name (query works)
- `/dca/N/mix_fader` — DCA fader (read via `state()`, NOT `query()`)
- `/dca/N/mix_on` — DCA mute (read via `state()`)

### DCA Membership (Bitmask)
- `/ch/XX/grp/dca` — bitmask of DCA assignments for channel XX
- `/bus/XX/grp/dca` — bitmask of DCA assignments for bus XX
- Bit 0 = DCA1, Bit 1 = DCA2, ..., Bit 7 = DCA8
- Example: value 4 = binary 100 = DCA3 only
- Example: value 5 = binary 101 = DCA1 + DCA3

### DCA Group Names
DCA names are stable board config. Membership is dynamic — read from the capture via `/ch/XX/grp/dca` bitmask.
```
DCA1: Vox        (singing vocals)
DCA2: Speaking   (pastor, announcements)
DCA3: Inst       (instruments)
DCA4: Aux        (auxiliary inputs)
DCA5: Monitors   (monitor sends)
```

## Meter Subscription

**IMPORTANT**: `/batchsubscribe` does NOT work for meters on this X32. Use request-polling instead:
```
/meters ,siii '/meters/0' 0 0 3
```
Poll every ~50ms with `/xremote` keep-alive. Responses come back as `/meters/0` with a blob.

## Meter Blob Structure

X32 meter blob format (verified 2026-02-18):
- First 4 bytes: LE int32 count (typically 70)
- Remaining: count LE float32 values (0.0-1.0 range)
- Indices 0-31: Channels 1-32
- Indices 32+: Aux inputs

Activity threshold: 0.0005 (float). Values are already positive (no abs needed).

## FX Parameter Mappings

FX parameters are at `/fx/N/par/XX` (01-64). Values are 0.0-1.0 normalized.

### Hall Reverb (Type 0)

Versatile reverb with 6 type presets (Hall, Ambience, Plate, Room, Chamber, Concert).
**Verified 2026-01-25**.

| Param | Name | Notes |
|-------|------|-------|
| 01 | Pre Delay | |
| 02 | Decay | |
| 03 | Size | |
| 04 | Damp | High frequency damping |
| 05 | Diff | Diffusion |
| 06 | Level | Output level |
| 07 | Lo Cut | Low frequency filter |
| 08 | Hi Cut | High frequency filter |
| 09 | Bassmult | Bass multiplier |
| 10 | Spread | Stereo spread |
| 11 | Shape | Early reflection shape |
| 12 | Mod Speed | Modulation speed |

### Dual Exciter (Type 50)

Dual-band exciter with separate low and high frequency processing.
**Verified 2026-01-25** by comparing UI changes to parameter reads.

| Param | Name | Range | Notes |
|-------|------|-------|-------|
| 01 | Tune Low | 1-10 kHz | Low band center frequency |
| 02 | Tune High | 1-10 kHz | High band center frequency |
| 03 | Peak Low | 0-100 | |
| 04 | Peak High | 0-100 | |
| 05 | Zero Fill Low | 0-100 | |
| 06 | Zero Fill High | 0-100 | |
| 07 | Timbre Low | -50 to +50 | 0.0=-50, 0.5=0, 1.0=+50 |
| 08 | Timbre High | -50 to +50 | **Key shrillness control** |
| 09 | Harmonics Low | 0-100 | |
| 10 | Harmonics High | 0-100 | |
| 11 | Mix Low | 0-100 | |
| 12 | Mix High | 0-100 | |

**Timbre** is the main tonal control:
- 0.0 = -50 (warmer/darker)
- 0.5 = 0 (neutral)
- 1.0 = +50 (brighter/edgier, can cause shrillness)

**For Tammy's shrillness**: Check par/08 (Timbre High). If >0.5, the exciter is adding brightness to high frequencies.

### Stereo Exciter (Type 22)

Single-band exciter (simpler than Dual Exciter). **Verified 2026-01-25**.

| Param | Name | Range | Notes |
|-------|------|-------|-------|
| 01 | Tune | 1-10 kHz | Center frequency |
| 02 | Peak | 0-100 | |
| 03 | Zero Fill | 0-100 | |
| 04 | Timbre | -50 to +50 | 0.0=-50, 0.5=0, 1.0=+50 |
| 05 | Harmonics | 0-100 | |
| 06 | Mix | 0-100 | |
| 07 | Solo Mode | 0/1 | On/off |

### Ultimo Compressor (Type 17, Type 47)

Vintage-style limiting amplifier. Same parameters for both type IDs. **Verified 2026-01-25**.

| Param | Name | Range | Notes |
|-------|------|-------|-------|
| 01 | ? | | (didn't change in testing) |
| 02 | Input | ∞-48 dB | Input gain |
| 03 | Attack | 1-7 | Attack time |
| 04 | Release | 1-7 | Release time |
| 05 | Output | ∞-48 dB | Output/makeup gain |
| 06 | Ratio | 4-20 | Compression ratio |
| 07-12 | Mode/other | | GR, LIMIT, ACTIVE, OFF switches |

### Precision Limiter (Type 11)

Broadcast-style limiter with knee control. **Verified 2026-01-25**.

| Param | Name | Range | Notes |
|-------|------|-------|-------|
| 01 | Input Gain | | |
| 02 | Output Gain | | |
| 03 | Squeeze | | Threshold/amount |
| 04 | Knee | | Soft to hard knee |
| 05 | Attack | | |
| 06 | Release | | |
| 07 | Stereo Link | 0/1 | On/off |
| 08 | Auto Gain | 0/1 | On/off |

### Dual Guitar Amp (Type 26)

Guitar amp simulator with cabinet modeling. **Verified 2026-01-25**.

| Param | Name | Range | Notes |
|-------|------|-------|-------|
| 01 | Preamp | 0-10 | Preamp gain |
| 02 | Buzz | 0-10 | Low-end buzz/growl |
| 03 | Punch | 0-10 | Mid punch |
| 04 | Crunch | 0-10 | Distortion character |
| 05 | Drive | 0-10 | Overdrive amount |
| 06 | Level | 0-10 | Output level |
| 07 | Low | 0-10 | Bass EQ |
| 08 | High | 0-10 | Treble EQ |
| 09 | Cabinet | 0/1 | Cabinet sim on/off |

### Other FX Types (TODO)

Add mappings as needed. Query FX parameters with:
```bash
python scripts/query.py --fx 1
```

## Known Issues

- **`/meters/0` channel meters read from the wrong slot (FIXED 2026-06-14)**: Symptom — channels
  read a flat 0.0 meter while carrying real signal (seen on ch9/ch19/ch20), and "working" channels
  were silently misattributed. **Root cause**: `parse_meter_blob()` assumed **2 values per channel**
  (`idx = (N-1)*2`), but the blob is **1 value per channel** (`idx = N-1`). Every channel except ch1
  (idx0, identical either way) was read from the wrong float — a channel "worked" only when its
  wrong slot happened to carry signal (often a main/aux meter in the idx≥32 tail). **Fix**: changed
  the stride to `idx = i` in `common.py` (one line). **Decisive test**: with a known live source on
  ch10 only (someone talking on the announcement mic), the speech tracked **idx9** (= ch10 under
  1-per) and idx18 (the 2-per slot) was dead; after the fix a fresh capture reported ch10 = 0.083
  and active (was 0.0003/inactive before). **False trail worth remembering**: an earlier pass
  "confirmed" 2-per because ch05→idx8 and ch30→idx58 looked right — but that was circular (it trusted
  the 2-per parser's own channel labels; idx8 is really ch9, idx58 is a tail meter). Isolating ONE
  known channel broke the circularity. **Implication**: all historical gain-staging channel levels
  (except ch1) were mis-attributed — treat pre-2026-06-14 captures' per-channel peaks with suspicion.
  The bus parser (`parse_bus_meter_blob`, `/meters/2`) already used 1-per and was unaffected.

- **OSC response misattribution (FIXED Mar 2026)**: The upstream `behringer_mixer` library stored all responses in a single global buffer, discarding the response address. With ~2000 queries per capture, responses arrived out of order and got attributed to the wrong query — 46% individual failure rate. Retries masked it but couldn't fix it: a "successful" retry could read a stale response from a different address. **Fix**: Vendored the library to `lib/behringer_mixer/` and added per-address response matching in `mixer_base.py`. Each `query()` now waits for its specific address via `asyncio.Event`. Retries reduced from 8-10 to 3 (only covering UDP packet loss). Warmup reduced from 3 queries to 1.

- **Query failures produce default values**: When all retries fail, `reliable_query()` returns the caller's `default` parameter. Common corrupted defaults: EQ freq → 0.5 (632Hz), comp/gate on → 0 (OFF), FX type → 0 (Hall Reverb). Mitigations:
  - **Background keepalive**: `/xremote` sent every 2s during capture keeps the UDP connection hot.
  - **Failure tracking**: `metadata.query_failures` is **always present** (since 2026-06-14) with `count` and `addresses` — `count == 0` means a clean capture. Gate auto-apply on it. (Before 2026-06-14 the key was omitted when zero failures, so an absent key was ambiguous.)
  - **Post-capture validation**: `validate_capture()` flags suspicious patterns (e.g., EQ freq at 0.5 with non-default gain).
  - **Diff suspicious flags**: `diff_sessions.py` marks changes TO/FROM default values with `[?]` prefix.

## Changelog

- **Jun 14, 2026 (at the board, later)**: **Fixed `/meters/0` channel meter parsing** —
  `parse_meter_blob()` used a 2-per-channel stride `(N-1)*2`; the blob is 1-per-channel (`N-1`).
  Diagnosed with a known live source on ch10 (speech tracked idx9, not idx18). Every channel but ch1
  was read from the wrong slot, so some read 0 despite signal and others were silently misattributed.
  One-line fix in common.py; validated by re-capture (ch10 0.0003→0.083, now active). Historical
  per-channel gain-staging (except ch1) is therefore unreliable. Also corrected a wrong intermediate
  conclusion from earlier the same day that had "exonerated" the parser (it trusted the bad parser's
  own channel labels — circular).

- **Jun 14, 2026 (at the board)**: Verified the Jun-10 safeguards live (pre-write verification refuses fabricated `old_value` against a live read; confirmed across matching/gross-mismatch/subtle-mismatch cases). Restored FX7 amp sim (par07→0.725, par08→0.4) — note this is live-only, the degraded values persist in the saved scene. `session_capture.py` now **always** writes `metadata.query_failures` (even `count: 0`) so consumers can reliably gate trust. Found two open issues: (1) `/meters/0` drops some channels entirely (see Known Issues — ch19/ch20); (2) the planned `session_capture.py` null refactor is downgraded — with the always-present failure count (0 is typical post-Mar-fix) plus pre-write verification, the value no longer justifies the analyze/extract/diff cascade risk. Revisit only if failures become common again.

- **Jun 10, 2026 (evening, post-session)**: Pre-write verification in `control.py --batch` — every command's claimed `old_value` is checked against a live board read before sending (tolerance 0.03; mismatches refused, listed in `BATCH_RESULT.refused_detail`), and the drastic-move check now runs against the live value. Motivated by transcript forensics on the day's session: a worker fabricated `old_value: 0.5` for `/fx/7/par/07` despite its extract showing 0.725, turning a "+0.05 nudge" into a real −0.175 cut. Also `query.py`: failed reads now return null (with `_val`/`_on_off` helpers) instead of plausible defaults (0.5 / ratio 5 / type 0); FX params render unreadable as null instead of omitting. **UNTESTED LIVE — see the TODO in docs/CORRECTIONS.md.** `session_capture.py` still has ~60 plausible-default sites (deferred, cascades into analyze/extract/diff).

- **Jun 10, 2026**: Auto-awesome hardening — moved deterministic glue from LLM workers into scripts. `control.py --batch` now validates before applying (address allowlist, value/index ranges, mute/scene/routing/DCA refused, drastic-move backstop vs `old_value`), writes the changelog itself (`--changelog/--phase/--iter`), exits 0/1/2/3 (all/load/validation/partial), keeps failures in `<batch>.failed.json`, prints `BATCH_RESULT {...}`. New `prepare_pass.py` generates the worker context brief (classification + channel lists + VENUE.md gain targets). `classify_channel()` now reads personnel names from CHANNELS.md and returns `unknown` (not `vocal`) for unrecognized labels. `splice_rta.py` keeps its source by default (`--delete-source` for old behavior), exits 1 if nothing spliced. `extract.py` errors on un-analyzed captures and invalid channel numbers. `update_peaks.py` rejects out-of-range channels/offsets. `meter_collector.py` output includes `ended_by` (stop_file vs max_duration).

- **Mar 11, 2026**: Root cause fix for OSC response misattribution. Vendored `behringer_mixer` to `lib/behringer_mixer/` and added per-address response matching (`_pending_queries` / `_matched_responses` dicts + `asyncio.Event` in `query()`). Eliminated 46% query failure rate. Reduced retry params: `reliable_query()` 8/0.2s → 3/0.05s, `reliable_on_off_query()` 10/0.1s → 3/0.05s, `warmup_connection()` 3 queries → 1. Added capture consistency verification to auto-awesome first pass.

- **Mar 4, 2026**: Query reliability improvements — background `/xremote` keepalive during capture, raised `reliable_query()` defaults to 8 retries / 0.2s delay, 3-query warmup, failure tracking in capture metadata, `validate_capture()` post-capture validation, suspicious change detection in `diff_sessions.py`. Removed hardcoded channel-to-instrument mappings — auto-awesome now classifies channels by mixer label. Added `--channels` flag to `extract.py`. Fixed `classify_channel()` gaps: "high tom", "e-guitar"/"e-gtr", "announc".

- **Feb 22, 2026**: Fixed on/off readback reliability — `reliable_on_off_query()` with 10 retries for all toggle parameters (HPF, EQ, gate, comp, insert, routing, bus sends). Reduces false-negative rate from ~2% to <0.05%.

- **Feb 18, 2026**: Fixed meter capture — replaced broken `/batchsubscribe` with `/meters` request-polling; fixed blob parsing from BE int16 to LE float32; updated activity threshold from 500 (int) to 0.0005 (float); fixed `average_peak` int cast to round().
- **Feb 15, 2026**: Full parameter verification (29/32 pass). Added matrix capture, channel/bus routing, DCA groups, bus→matrix sends, main→matrix sends. New control.py args: --mute/--unmute, --pan, --comp-ratio, --comp-mix, --comp-mgain, --gate-range. New analyze.py checks: livestream routing, DCA coverage, matrix EQ. Documented comp knee (stepped 0-5), matrix/DCA OSC addresses.
- **Jan 25, 2026**: Fixed pan capture, stereo link detection, insert_sel mapping, added Dual Exciter params
- **Jan 18, 2026**: Fixed EQ/dynamics/FX read/write, meter blob parsing, compressor ratio display, HPF queries
