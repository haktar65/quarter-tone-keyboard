# Quarter-Tone Keyboard (QTKB) – Research & Concept

## Project Goal

Build a high-quality, stage-ready quarter-tone keyboard as a MIDI input device for a professional player.

Public shorthand for GitHub-facing material: `QTKB`.

Fixed top-level goals:

- quarter-tone grid with `24` tones per octave
- high-quality, repeatable playing feel
- stage-ready controls and robust hardware
- custom mechanics, sensing, electronics, and firmware

## Current Mechanical Direction

Update June 2026: the active target category is now a synthesizer / semi-weighted action with integrated aftertouch.

Primary feel reference:

- Access Virus C
- Fatar-family synth keyboard feel

This replaces the previously explored deeper piano-like intermediate branch as the active target mechanism.

## Pianist-Critical Requirements

The following remain decisive for the active branch:

- professional appearance and tactile quality
- reliable touch distinction between main keys and quarter-tone keys
- controlled, musically usable aftertouch
- consistent response across the full keyboard
- no cheap controller feel

The active branch no longer optimizes around hammer-action-like proportions.

## Fixed Decisions That Remain Active

The branch change does not affect these decisions:

- layout principle: Kassel Principle
- scope: `61` main keys plus `61` quarter-tone keys
- key sensing: one Hall sensor per key
- aftertouch principle: travel into an elastomeric stop rather than FSR-based force sensing
- first firmware stage: Teensy-only sensing, motion interpretation, and direct MIDI output
- stage focus: USB-MIDI, 5-pin DIN, performance controllers

## Mechanical Consequences of the New Direction

The active synth / semi-weighted branch implies:

- shallower action depth than the archived piano-like branch
- lower moving mass and less emphasis on long piano-style front lever arms
- a compact `MWT` planform with `50 mm` head length, `2 mm` lip, and `35 mm` tail length; the detailed, parameterized layout is held in `docs/CAD/Design/MasterLayout.csv`
- aftertouch must be designed into the base mechanism from the start
- pivot, travel, and return-force geometry must be re-derived from the synth-action category, not reused from the archived branch
- QT integration should be solved against the lighter action family, not against a deep hammer-style package

## Open Geometry Questions for the Active Branch

The following items now define the active research backlog:

- exact Access Virus C keybed family / concrete Fatar reference if identifiable
- main-key travel target for the synth branch
- black-key travel target for the synth branch
- pivot position and effective lever arms for a synth-like mechanism
- required pivot-axle capture in lever direction; the first print suggests the current wrap is too small, so a roughly `180 deg` capture should be tested as an active candidate where spacer washers already retain the axle laterally
- whether reducing the lever-side pivot support land to `5 mm` in the local washer zone remains mechanically acceptable inside the available `6.84 mm` width when that local contact region is executed in Tough Resin
- aftertouch onset travel, reserve travel, and target force range
- how the quarter-tone rows should be coupled to the shallower main-key geometry
- Hall sensor placement for the new shallower package

## Active Zero-Stop Guide Direction

Update September 2026: reject the radial splint / PTFE-tube guide near the
aftertouch buffer. The small-radius, family-specific bent splints make the
reaction-group construction unnecessarily difficult. The active prototype
instead uses the pivot axis and a guide at the rear zero stop as two separated
points of lateral `X` guidance.

- retain the shared pivot axis as the front guidance point
- place the brass guide splint and its PTFE guide at the rear zero-stop
	structure, about `75 mm` behind the pivot; it must be mechanically separate
	from the hard zero-stop contact function
- move the key's zero-stop lip slightly forward of the splint / guide line so
	the lip reaches its unobstructed stop face without interference from either
	the splint or the PTFE guide package

- use `5 x 4 mm` PTFE tube, compressed externally to an approximately
	`4 mm` in `X` by `6 mm` in `Y` oval section. The larger `Y` compliance accommodates the small
	kinematic migration at the rear guide while the narrow `X` direction provides
	lateral location
- use a `10 mm` axial PTFE bearing length as the first prototype value. It is
	intended for lateral control with the pivot as the second bearing point, not
	as a torsional bearing about `Y`
- keep the PTFE tube vertical in global `Z`. Tilt the straight brass splint
	by `4 deg` in its local `YZ` plane so it is approximately parallel to the
	tube around the middle of the QST stroke; the resulting endpoint mismatch is
	about `+/-3.6 deg` for the `7.17 deg` QST full-aftertouch rotation
- use a rounded and polished brass splint with `25 mm` free working length.
	At the QST governing case, a rear guide `75 mm` behind the pivot moves about
	`9.4 mm` in `Z` and `0.59 mm` in `Y` at `7.2 deg` full aftertouch. The
	`25 mm` free length preserves the `10 mm` PTFE engagement through that stroke
	with a practical end reserve; do not reduce it to `22 mm` until actual
	travel, tube deformation, and assembly tolerances are measured
- do not claim that this guide controls rotation about `Y`; validate remaining
	torsional freedom at the pivot and rear guide in the physical prototype

The first fabrication method is a straight, `4 deg`-tilted brass splint in a
printed rear guide block with a vertical PTFE tube. No radius-specific forming
jig is required. Prototype the oval PTFE section for friction, wear, `X` play,
and its actual available `Y` compliance before propagating the package across
all key families.

### Optional Aftertouch Stamp Catch Guide

An optional passive secondary guide may surround the key-side aftertouch stamp
with a shallow fixed tray. It is not part of the normal guiding system: pivot
and rear zero-stop guide remain authoritative.

- keep more than `0.5 mm` radial clearance around the stamp, so it remains
	non-contact in normal playing and normal aftertouch
- use only `4-6 mm` first-pass capture height, with generous lead-in radii and
	rounded stamp edges; do not turn it into a long sliding bearing
- its purpose is to catch exceptional side load from glissando or wide playing
	spans before the stamp is forced substantially sideways
- validate under full aftertouch and side load that first contact does not
	appreciably alter vertical end position, aftertouch force, or Hall signal

## Active Aftertouch Reaction Direction

Update August 2026: arrange the fixed reaction group horizontally in global
`XY` at the full-aftertouch position. The key-side stamp or contact face is
intentionally angled relative to the local key surface so that its face is also
horizontal at full aftertouch.

- the full-aftertouch reaction acts predominantly in global `Z`, rather than
	introducing a systematic `Y` component into the pivot and guide splint
- normal-travel to full-aftertouch motion produces only a small controlled
	tangential displacement in the felt contact layer; current first-pass values
	are about `0.10 mm` (`MWT`), `0.12 mm` (`MST`), `0.16-0.36 mm` (`QWT`), and
	`0.21-0.40 mm` (`QST`)
- use a smooth, continuous, limited-area contact face rather than a broad
	clamping interface; the felt absorbs the residual angle and displacement
- for FDM prototype stamps, print upright with the load-bearing contact face
	horizontal and uppermost. The vertical reaction load then acts principally
	in compression through the layer stack, and no support touches the functional
	contact face

## Electronics and Firmware Direction

The action-family switch does not change the preferred electronics architecture:

- Teensy handles both the real-time sensor front-end and the first MIDI-processing stage without a second processor
- Hall sensors remain the key-position sensing basis
- selected Hall sensor: `Allegro A1324LUA-T`, a linear ratiometric analog Hall sensor in the `TO-92S` package; use one sensor per key
- use the continuous analog position signal for velocity threshold timing and aftertouch evaluation
- multiplexed analog acquisition remains acceptable
- a later protocol / configuration back-end and optional internal sound generation remain possible extensions, to be revisited once the keyboard is operational

## Candidate Signal Processing And System Options

The first stage is Teensy-only. The following processing details and later
extensions are working directions, not a finalized protocol or hardware choice:

- calibrate each key at rest, normal-travel / aftertouch onset, and a repeatable full-aftertouch reference under a defined force. Map corresponding points to common values across all four key families; `80%` of the normalized range for the normal endpoint is an illustrative starting point, not a fixed decision
- verify sensor monotonicity and the relation between magnetic signal and travel. Piecewise linear scaling is a first candidate; use a measured calibration curve if needed. Normalized aftertouch position is not a direct measurement of force
- consider `16-bit` normalized position and signed velocity fields for keys and analog controls. The representation does not imply `16-bit` ADC accuracy; the precise velocity units, filtering, encoding and transport remain open
- derive motion from successive time-referenced scans, without a second measurement of each key within a scan. For the first playable version, test a simple two-position attack-velocity estimate and adjustable response curve on the Teensy; distinguish attack velocity from continuous signed motion. Record representative raw trajectories before adopting more elaborate rules
- keep calibration data available to the Teensy for independent scanning; a back-end web application could display raw values, guide calibration, and send updated parameters. Storage, versioning and safe updates are not yet designed
- preserve USB-MIDI and 5-pin DIN as stage interfaces. Conventional MIDI, optional MPE and OSC are candidates; MPE and per-note expression depend on the receiver, channel allocation and output bandwidth. Routing and USB device/host roles remain open
- later back-end candidates include a Raspberry Pi, x86 mini-PC, or an Ethernet-equipped ESP32 for protocol / configuration tasks. An ESP32 is not a host for SuperCollider or Pianoteq; any processor split and link remain open
- standalone audio is an optional expansion. A stereo DAC with balanced line outputs and a headphone path is a stage-oriented candidate; sound quality, latency, CPU load and the `24`-tone mapping require testing with the chosen engine and interface

At `2 kHz`, transmitting all `122` keys as two `16-bit` values would require
`976 kB/s` before identifiers, timestamps and framing. Event-based transmission
may reduce average traffic, but must retain attacks, releases, relevant motion
history and bounded latency. Link, event format and buffering are not decided.

## Active Multiplexed Scan and Decoupling Direction

Update September 2026: the initial electronics prototype is a complete grouped
Hall-sensor front end, rather than a single sensor on an ideal short connection.

- use `8 x CD74HCT4067` analog multiplexers for the `5 V` Hall-sensor signal
	path, each with a separate Teensy analog input. The four address lines are
	shared and can be driven by the Teensy's `3.3 V` logic because the HCT inputs
	have TTL-compatible thresholds. The `16` address positions provide capacity
	for `128` sensor inputs
- the A1324LUA-T and HCT multiplexers require a nominal `5 V` supply. Reduce
	each mux output to the Teensy's `0-3.3 V` analog range with one divider per
	mux, not one per sensor. A `10 kOhm` series / `12 kOhm` to ground divider
	using `1%` resistors is the first prototype candidate; check supply and
	resistor tolerances, power sequencing, protection, and ADC settling before use
- eight analog input pins are not eight ADCs: the Teensy 4.1 has two converters,
	so the eight readings of an address block are taken sequentially or in pairs,
	and are not simultaneous
- treat the eight mux outputs at a common address as an atomic acquisition
	block. Complete all eight readings of block `n`, change the common address to
	`n + 1`, then process or queue block `n` while the next block settles
- target a `0.5 ms` full scan (`2 kHz` per key): `31.25 us` per address block,
	including the eight ADC acquisitions and any work that cannot overlap settling.
	This is an unverified target, not a measured performance guarantee
- start with about `90 us` address settling. This is intentionally conservative
	and should cover the selected Hall output, harness, mux, and ADC acquisition
	path; raw ADC data determines whether it can be reduced. At that allowance,
	the scan cannot meet the `0.5 ms` target even when processing overlaps settling
- do not add Hall-output capacitors initially. They are a dynamic signal filter
	and can worsen address-switch settling; they require a demonstrated noise
	benefit before becoming part of the design
- retain minimal group-level supply decoupling independently of the chosen mux
	settling time: `10 uF` at both physical ends of a group, plus `100 nF` at the
	mux/group supply injection and at the far end when the harness is long
- do not provision `100 nF` at every sensor initially. Add sensor-local parts
	only if a full-group test shows a local supply-noise mechanism which the
	group-level capacitors do not suppress
- acquire and transmit data asynchronously from the periodic scan. USB-MIDI,
	debug logs, and a future protocol back-end must consume buffered events rather
	than introduce timing jitter into address-block acquisition

The important distinction is between selected-channel signal settling and
supply-rail decoupling. A `90 us` wait may be more than sufficient for the
former, but does not by itself lower the local VCC/GND impedance during digital
switching or key motion. The first group test must compare `10`, `20`, `40`,
`60`, and `90 us` waits while recording raw rest noise, address residue,
repeatability, travel headroom, and supply ripple. This measurement, using the
intended cable length and scan load, decides both the final wait time and
whether additional ceramic capacitors are justified.

## Active Hall Crosstalk Assessment

Current working concern:

- the closest known intra-group Hall-sensor case is inside `QWT`, especially the `E/F` neighbor pair
- the current rough geometry uses cylindrical magnets `4 x 3 mm`
- the active own-magnet operating region is expected around `2-3 mm` from its own Hall sensor in the relevant near-contact region
- the same local pair can place a neighbor magnet at about `15 mm` lateral offset in `X`
- the rest position of a non-pressed neighboring key is currently assumed to keep its own magnet about `12-13 mm` above its own Hall sensor in `Z`

Current prototype observation (August 2026):

- in the tested sensor / magnet arrangement, a lateral `X` offset of `10 mm` produced no practically visible neighbor response; this is stronger evidence than the earlier conservative dipole estimate, but remains geometry-specific until confirmed in the final lever layout
- the observed useful own-magnet distance span is about `8 mm`; calibrate each key's rest value and full-travel value individually rather than requiring identical absolute sensor placement across all keys
- steel hardware near a sensor can redirect the own-magnet field and must not be treated as equivalent to a laterally offset neighbor magnet; brass remains preferred for the adjustable guide splints

First-order interpretation:

- the relevant magnetic coupling should be treated with a dipole-like first estimate, so field influence falls roughly with `1/r^3`, not with `1/r^2`
- for the actively pressed key, a `15 mm` lateral neighbor is therefore expected to be small compared with the own-magnet signal once the own magnet is only about `2-3 mm` from its own sensor
- for the non-pressed neighboring key, the situation is less favorable because the comparison is then no longer `2-3 mm` versus `15 mm`, but roughly `12-13 mm` versus `15 mm`
- this means a visible neighbor-induced offset in the idle or upper-stroke signal is plausible even if the main active stroke remains dominated by the own magnet

Current risk interpretation:

- the primary risk is not currently seen in the main stroke of the pressed key
- the more credible risk is crosstalk in the upper signal region of the non-pressed neighbor, and possibly in the later expression / aftertouch interpretation window
- if no activity is derived from the rest-near zone, crosstalk there is largely irrelevant from a musical-control perspective
- a moderate, systematic influence in the expression or aftertouch region is considered more acceptable than ambiguity in the main attack / velocity region

Current project interpretation:

- `QWT E/F` should be treated as the worst-case crosstalk pair for prototype verification
- the present expectation is that the main stroke may still remain usable without mechanical redesign even if the upper signal region shows measurable neighbor influence
- if the crosstalk is mostly systematic and appears mainly in expression / aftertouch, later compensation in signal processing remains a viable option
- compensation should only be considered after direct measurement of the worst-case pair; it should not be assumed as a substitute for first-order geometric sanity

## Active Zero-Stop Damping Decision

Update June 2026:

- the rear zero stop remains a hard geometric rest-height reference, not a soft free-working stop
- acoustic damping at the zero stop may be added, but only as a thin, strongly constrained working layer in front of a hard rail
- preferred first damping forms are a small solid profile or strip in `TPU` or `PORON`, not a hollow profile
- hollow profiles remain possible as acoustic experiments, but they are not the preferred reference-defining construction because they are more prone to hysteresis, temperature sensitivity, and rest-height drift
- shrink tube may still be used around separate trim-mass pieces as a pragmatic noise-reduction measure, but it should not be shrunk directly on the mounted `ASA` lever and should not define the zero-stop geometry

## Archive Boundary

The previously explored piano-like intermediate branch is now preserved only as an archive snapshot under:

- `docs/archive/SteinwayLike/Research.md`
- `docs/archive/SteinwayLike/BuildGuide.md`
- `docs/archive/SteinwayLike/MP5GeometryReference.md`
- `docs/archive/SteinwayLike/SteinwayLikeArchive.md`

Those files remain useful as historical design context, but they no longer define the active geometry target.

Historical archive terminology may still use earlier internal abbreviations.

## Immediate Next Steps

- identify the best usable Access Virus C / Fatar reference data
- define the active coordinate system for the synth branch
- establish first main-key synth geometry targets
- derive quarter-tone packaging rules from the new shallow action category
- test whether a roughly `180 deg` pivot wrap gives enough directional stiffness in the lever while remaining practical with the washer-retained axle concept
- test whether a local reduction of the lever-side pivot support land to `5 mm` in the washer zone is still stiff enough when printed in Tough Resin
- measure the `QWT E/F` Hall crosstalk worst case and separate main-stroke relevance from expression / aftertouch relevance before changing magnet polarity or local sensor topology
- build a single-key prototype around the synth-action assumptions