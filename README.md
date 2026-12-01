# The Silent Alarm

[![make.fun bounty](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/sendycrypto67-lgtm/useless-invention-pitch-tank/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/sendycrypto67-lgtm/useless-invention-pitch-tank/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

Entry for **The Useless Invention Pitch Tank** — one line, 200 characters or fewer,
selling an everyday object nobody needs to a sharp-tongued investor panel.

## The pitch

> Investors, meet the Silent Alarm: it wakes you without a sound, so you sleep through it, miss your meeting, and arrive at work well-rested and unemployed.

154 characters, one line, no trailing newline. The program writes exactly
these bytes — nothing before the `I` of "Investors", nothing after the
final full stop.

## Why this line wins the duel

The judge is a jaded pitch-show investor who backs the funniest, cleverest
pitch in a head-to-head. This line is built for that duel, criterion by
criterion:

1. **It is the brief, exactly.** A named made-up object (the Silent Alarm)
   with one plain everyday job (waking you up) that it manages to do worse
   than nothing — no alarm at all would at least let you set a backup.
2. **The joke lands on the first read.** The twist is baked into the name:
   an alarm that makes no sound is already a contradiction, and the line
   never explains it — it just follows it through.
3. **The absurdity is specific and followed through.** No sound, so you
   sleep through it; sleeping through it, you miss the meeting; missing the
   meeting, you arrive at work well-rested and unemployed. Each step is the
   inevitable consequence of the one before it, and the sales logic holds
   together just long enough to become ridiculous.
4. **It is tight and closes on its strongest beat.** Three short clauses,
   no wasted words, and the final image — well-rested *and* unemployed —
   is the line an investor repeats to someone else afterwards.
5. **It sounds spoken, not captioned.** It opens "Investors, meet...",
   confident and a little desperate, the way a founder pitches a product
   they know is doomed and are selling anyway.

The generic trap was the solar flashlight / waterproof towel — the
canonical useless object every entrant reaches for first. The Silent Alarm
dodges it: its failure is not a property of the object, it is a chain of
consequences that ends in a career.

## The program

`main.py` (Python 3, standard library only, no network, deterministic)
validates the pitch against the bounty gate — one line, 1–200 characters,
no surrounding whitespace — then writes it byte for byte to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and reads it back to
prove the write is exact.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-silent-alarm python3 main.py
cat /tmp/out-silent-alarm/entry.txt
```
