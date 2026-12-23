# Notes — Empty Mug, 3 PM: One Text, 160 Characters

Gate: `/output/entry.txt` must be UTF-8, 1–160 characters, not only whitespace.
Judge rubric, most important first:
1. A text from an empty coffee mug at 3 PM asking for an afternoon refill.
2. A joke that lands, with a specific, surprising turn — not a generic empty complaint.
3. The mug's own voice: thirsty, a little dramatic, stuck at a desk all afternoon.
4. Punch and tightness; every word earns its place, last words carry the laugh.
5. Clean everyday humor; nothing crude, mean, or obscure. One clean joke, not stuffed.

## Candidates (character counts verified by script)

1. (121) "hi, your mug. it's 3pm, i'm empty, and you've checked your phone 9 times. one of us needs coffee, and it's not the phone."
   - 1: explicit mug/3pm/coffee. 2: specific "9 times", neat turn. 3: dry, put-upon mug voice. 4: tight, last clause lands. 5: clean. Strong runner-up; the phone gag is slightly familiar.
2. (100) "3pm check-in from your mug: still empty, still on your desk, now emotionally available for a refill."
   - 1: fully on subject. 2: "emotionally available" is a mild turn, not a real laugh. 3: good desk-bound voice. 4: tight. 5: clean. Too polite to beat a sharper joke.
3. (106) "you've watered the plant, charged your phone, and fed yourself. i'm the mug. it's 3pm. i also need coffee."
   - 1: on subject, coffee explicit. 2: list escalation is relatable but predictable. 3: neglected-mug voice works. 4: staccato beats help, ending is flat. 5: clean.
4. (109) "your mug here. 3pm, still empty, reading your emails upside down all afternoon. refill me before i reply-all."
   - 1: mug, 3pm, empty, refill all explicit in 109 chars. 2: "reading your emails upside down" is specific to a mug stuck facing its owner across a desk, and the reply-all threat is a surprising escalation. 3: thirsty, dramatic, desk-stuck — exactly the brief. 4: no wasted words; the final word "reply-all" carries the laugh. 5: clean break-room humor. WINNER.
5. (105) "this is your mug at 3pm. the coffee ring i left is not a refill, it's a memorial. please act accordingly."
   - 1: on subject. 2: "memorial" is a vivid image. 3: dignified, dramatic mug. 4: "please act accordingly" trails off instead of punching. 5: clean. Good image, weak ending.
6. (104) "3pm. i'm your empty mug, you're rereading the same email, and the kettle is right there judging us both."
   - 1: on subject. 2: shared-slump scene is specific. 3: conspiratorial mug voice. 4: ends on "both", laugh is diffuse. 5: clean.
7. (113) "hi, mug here. i held your morning together and got ghosted by lunch. 3pm refill or i tell the stapler everything."
   - 1: on subject. 2: "ghosted by lunch" + stapler gossip is charming. 3: strong dramatic voice. 4: two jokes compete; ending softer than candidate 4. 5: clean. Close second.
8. (120) "breaking: local mug, empty since morning, spotted at 3pm begging for a refill. owner 'just finishing one thing' since 9."
   - 1: on subject. 2: news format + "since 9" is specific. 3: fails voice — a headline, not the mug texting. 4: longest, ending is a quote not a punch. 5: clean.

## Decision

Candidate 4 wins on criteria 2 and 4 while fully satisfying 1, 3, and 5:
one clean joke, a desk-specific image (upside-down emails), a dramatic
mug voice, and the laugh saved for the very last word.

## Verification

`python3 main.py` writes `/output/entry.txt`; read back by script:
109 characters, 109 bytes, UTF-8, non-whitespace — inside the 1–160 gate.
