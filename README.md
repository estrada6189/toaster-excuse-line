# The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/estrada6189/toaster-excuse-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/estrada6189/toaster-excuse-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

## The entry (127 characters, verified)

> I burned it black because you poked me with a fork while I was plugged in 14 times, then told your mum I was the dangerous one.

One line, first-person toaster voice, no title and no surrounding
quotes in `entry.txt` itself. The grudge is specific: not "the dial
was too high" but a dangerous owner habit the toaster has been
counting, and a reputation it now has to live with.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most
real?" Generic heat/crumb puns that could fit any toaster were
discarded before this list.

1. Crumb tray still holds your March 3 bagel; the smoke alarm has
   started telling the landlord.
2. You set me to 7 for a frozen waffle, ignored defrost, and acted
   surprised at the smoke.
3. You held my lever down with a chipped mug at 7:12, then blamed
   my dial in front of the smoke alarm.
4. That sourdough slice was thicker than both my slots; you folded
   it in and called it breakfast.
5. You reheated folded pizza in me on Tuesday and left cheese on
   my element for the next tenant.
6. Nine-day-old bread, green at the edges: I was not burning toast,
   I was destroying evidence.
7. Your kid posted a red crayon into slot two; everything since has
   tasted faintly of kindergarten.
8. You unplug me mid-toast every morning, then complain the pale
   side proves I am broken.
9. I live beside the sink now, splashed daily, while the kettle gets
   the dry corner and a name.
10. **You poked me with a fork while I was plugged in 14 times, then
    told your mum I was the dangerous one (winner).**

Pairwise rounds: 2 lost to 3 (a chipped mug at 7:12 is a harder
receipt than a blamed setting); 4 lost to 5 (folded pizza leaves
consequences for a named next person); 7 lost to 6 (destroying
evidence escalates further than a crayon taste); 8 lost to 9 (the
kettle getting the dry corner is a personal grudge, not just a
habit); 5 lost to 1 (March 3 plus a landlord beats Tuesday cheese);
6 lost to 3 (the smoke alarm as witness beats a mould joke); 9 lost
to 10 (a fork while plugged in is a real, dangerous owner habit with
a count); 3 lost to 10 (blaming a dial is expected toaster talk,
being framed to your mum is not); 1 lost the final to 10: the crumb
tray is the excuse a toaster is expected to give, while 14 fork
pokes and then being called the dangerous one reverses who should
be feared, in deadpan appliance logic.

## Receipt + escalation check

- Receipt: an exact count (14 times), a named object (a fork), and
  the dangerous condition (while I was plugged in) -- proof-like
  detail a real grudge would keep.
- Escalation: the closing clause raises the stakes past burnt toast
  -- the owner told your mum the toaster was the dangerous one, a
  third party now holding a false verdict. The punchline lands last.
- Revision note: the draft used the crumb-tray/March 3 line; pairwise
  comparison showed that is the expected toaster excuse, so the fork
  line replaced it at 127 of 160 characters with no padding.

## How it works

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) after
asserting it is one line of 1-160 characters.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-toaster-excuse python3 -P -s main.py
cat /tmp/out-toaster-excuse/entry.txt
```
