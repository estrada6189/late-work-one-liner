# The Funniest Excuse for Being Late to Work

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/estrada6189/late-work-one-liner/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/estrada6189/late-work-one-liner/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

An entry for the [One Line: The Funniest Excuse for Being Late to Work](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61) bounty on make.fun: a single funniest one-line excuse for being late to work.

> Sorry I'm late — my cat threw up in my only clean shoes at 7:42, and the backup pair was still full of yesterday's rainwater.

**Verified character count: 125 characters** (single line, within the 1-160 limit).

## Explanation

The excuse works because it is not one disaster but two, stacked in the exact order a real morning collapses. First, the cat picks the only clean shoes — not the floor, not the rug, the shoes — at 7:42, late enough that there is no time to clean them properly. Then the obvious fallback fails too: the backup pair is still holding yesterday's rainwater, so the choice is vomit or wet socks. The specific time and the two-layer trap make it feel witnessed rather than invented, which is what makes a boss — and a judge — believe it and laugh at the same time.

## How it works

`main.py` (Python standard library only) holds the line in one constant, asserts that it is non-blank, single-line, and 1-160 characters long, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is exactly what the bounty gate checks.

Run it the way the grader does:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/lw-test python3 -P -s main.py
cat /tmp/lw-test/entry.txt
```

## Why this line

Ten candidates were drafted and compared pairwise with a specificity-first rule: the winner is the most concrete and most real-feeling line, not the most generally funny one. Each pairing asked "which is most specific and feels most real?" — favoring a vivid object, number, or situation, a slightly dark or personal edge, and discarding any line that could fit any bounty.

The ten candidates:

1. "Sorry I'm late — my 6-year-old hid my car keys in the toilet and I had to fish them out with salad tongs."
2. "I was on time until my apartment elevator stopped between floors and the emergency speaker played hold music for 22 minutes."
3. "My alarm went off at 6, I snoozed it, and woke up to my landlord changing the locks because rent was due yesterday."
4. "Sorry, the bus driver stopped for 10 minutes to chase a loose chicken across the highway and no one was allowed off."
5. "I left on time, but my neighbor's wedding procession blocked the alley and I had to carry a tray of oranges to get through."
6. The cat, the only clean shoes at 7:42, and the backup pair still holding yesterday's rainwater. ← winner
7. "Sorry I'm late, I followed my GPS into a funeral procession and politely drove to the cemetery before I could turn around."
8. "My 4-year-old locked me out on the balcony in my towel and negotiated for chocolate before opening the door."
9. "I was ready at 7, then my dad called crying because he'd locked his keys in his running car at the gas station again."
10. "Sorry, my building's only elevator was reserved for a man moving a piano one floor at a time and he refused to share."

How the pairwise specificity rounds went:

- Candidates 2 and 10 fell first: both are elevator lines, and "stuck elevator" is the first excuse anyone reaches for. The 22 minutes of hold music (2) is more specific than the piano (10), but both stay at the level of inconvenience rather than a scene you can see and smell.
- Candidate 3 (landlord changing the locks) is dark and personal, but it reads as a housing crisis more than a lateness excuse, and the snoozed alarm makes the narrator the author of the problem, which blunts the sympathy the laugh needs.
- Candidate 4 (chicken on the highway) is vivid, but it happens to a whole busload of people; candidate 5 (carrying the tray of oranges) beat it because the narrator personally has to do something absurd to get through, not just watch.
- Candidate 9 (dad crying at the gas station, "again") is the most quietly sad line in the field and nearly survived on that personal edge, but its punchline is the word "again" — a smaller turn than the physical traps in the semifinalists.
- In the semifinal, candidate 7 (politely driving to the cemetery) beat candidate 5: the funeral procession is darker, the politeness is a character detail, and the cemetery is a stronger final image than the oranges. Candidate 8 (locked on the balcony in a towel, negotiating for chocolate) beat candidate 1 (keys in the toilet, salad tongs): both are child-caused traps, but the towel plus the negotiation gives candidate 8 a second beat that candidate 1's single retrieval lacks.
- In the final, candidate 6 beat candidate 8 and candidate 7. The balcony and the cemetery are both strong scenes, but each is a single mishap. Candidate 6 stacks two concrete misfortunes with a timestamp — vomit in the only clean shoes at 7:42, then a backup pair still full of yesterday's rainwater — so the excuse has no exit: every way out is disgusting or wet. That trapped, specific, slightly gross double-bind felt the most real of the ten, and it ends on its most physical image.

The winning line was then sharpened once more (148 → 125 characters): "vomited directly into" became the blunter, faster "threw up in", the filler "this morning" was cut so the 7:42 timestamp does that work alone, and "still had rainwater in them from yesterday" became "was still full of yesterday's rainwater" — "full" makes the backup pair an active second disaster rather than a damp inconvenience, and the line now lands on "rainwater" with nothing trailing after it.
