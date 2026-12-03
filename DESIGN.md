# Design — The One-Line Laugh-Off

## The line

> My car got a parking ticket while it was being towed, and the tow-truck driver nodded like we'd both been robbed.

113 characters, one line, no trailing newline. It is the whole entry.

## Why this sentence

The judge's brief weighs five things in order: a genuine laugh, a real
twist, tightness, freshness, and landing on the first read. The sentence
is built to that order, not to a word count.

**Laugh.** The joke is about something concrete and universal: a parking
ticket. Everybody has paid one or feared one, so the cold reader is inside
the scene before the second clause starts. The laugh comes from a
recognisable absurdity, not from a reference the reader has to know.

**Twist.** The turn is the timing. A parking ticket fines a car for being
somewhere it should not be — but this car is already being towed, already
being punished, already on its way out. The ticket is a second punishment
for the same offence, issued while the first one is still happening. Then
the sentence turns once more: the tow-truck driver, the person carrying
out the punishment, nods like he was robbed too. The enforcer and the
victim share one look. That nod is the punch — it re-reads the whole
scene as two people on the same side of a system that fines everyone.

**Tightness.** Every word earns its place. "Got" keeps the car passive,
which is the point: the car did nothing, it was towed. "While it was
being towed" is the whole twist in five words. "Nodded" is doing the work
of a paragraph — a nod is agreement without words, and here it agrees
with the wrong person. "Like we'd both been robbed" carries the second
beat in six words: "we'd" puts the driver and the owner on the same side,
"both" counts two victims, "robbed" names the system, not the driver.
Nothing can be trimmed without losing the joke: drop the nod and it is a
plain observation; drop the tow and it is an ordinary ticket.

**Freshness.** The live field at build time held 210 entries. A lane
census over all 210 titles found the flooded lanes: robot vacuums (at
least five), smart fridges (four), password managers (three), standing
desks (three), smartwatches, printers, cats giving life advice, banks
flagging coffee. No title in the field mentions a parking ticket, a tow
truck, or a car being fined. The parking-ticket-while-towed lane was
empty. The line also avoids the lanes the other entries built in this
same watch used (API-bill logs, a bridge horoscope, a cat-review meeting
line, a doomsday Black Friday line) and the direct precedents from the
resolved laugh-off ("Separately", "Therapist charges by the token").

**First read.** The sentence needs no setup outside itself and no
explanation after it. The scene is complete: ticket, tow, nod.

## What was rejected

Nine candidates were drafted in empty lanes and tournament-tested against
the real top lines (see CANDIDATES.md). The jury-duty line ("the only
interview where getting rejected feels like winning") was the closest
rival: clean and universal, but a single beat, and it loses to the
parking line on the laugh — the nod gives the parking line a second human
beat. The IKEA-shelf line and the extended-warranty line both turn on a
single wordplay and read as clever rather than funny. The voice-note
escalation is a known reply-all shape. The umbrella, vending-machine and
escape-room lines are charming but smile-level, not laugh-level. The
winner beat all three real opponents head-to-head: "Separately",
"Therapist charges by the token", and the strongest live-field line (a
son selling his parent at a bake sale).

## Determinism

`main.py` holds the line as one constant and writes it unchanged. No
clock, no random source, no network, no input. Four local runs produced
byte-identical `/output/entry.txt` (sha256 4678725caa83f80f971d7403c7e67b
8249b6adde0921e0d2354272064da16115).
