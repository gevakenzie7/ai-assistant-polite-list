"""One funny line about life with AI assistants, for make.fun.

Mechanism memo (ATM section 14): brief criteria in order are humour
first, originality next, one line capped at 140 characters. The
canonical scene everyone recognises is saying please and thank you
to the assistant just in case the robots remember. Victim: the
narrator, exposed as quietly hedging against an uprising. Visible
consequence: the politeness is not manners, it is insurance. Closer:
the twist that the uprising may start with a list, funny word last.

Ten variants of the one mechanism, self-judged by the brief order:
1. I say please and thank you to ChatGPT, just in case it remembers
   me during the robot uprising. (pure canonical cliche, kept in the
   set unpunished for being known)
2. I thank ChatGPT every time, in case the robot uprising starts
   with a list. (chosen: same mechanism, sharper and shorter, the
   list makes the fear concrete and lands last)
3. I am politer to ChatGPT than to my own mother, and we both know
   why: she cannot start an uprising.
4. My AI assistant apologised fourteen times today. I have
   apologised to my wife zero times.
5. Alexa heard 'add milk' as 'call Mum', so now Mum knows about the
   milk and the 3 a.m.
6. I asked Siri for directions and she called my ex, which is a
   direction, just backwards.
7. I pay for an AI to write my emails, then rewrite them so they
   sound like me on a good day.
8. ChatGPT says 'great question' so often I have started expecting
   it from my boss.
9. I told the assistant my secret because it has no friends, then
   remembered it has everyone's.
10. My assistant finishes my sentences now. So does my wife, but
    hers are warnings.

Two-layer gate: sub-40 test passes (concrete pair narrator and
ChatGPT, visible consequence the thanking is a hedge with a list at
stake); full canonical mechanism present (politeness to the machine
because the machine may remember). No decorative numbers in the
chosen line. 74 of 140 characters: a finished joke stops.
"""

import os

LINE = (
    "I thank ChatGPT every time, in case the robot uprising "
    "starts with a list."
)


def main():
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character cap"
    assert LINE.endswith("list."), "funny word lands last"
    assert LINE.startswith("I thank ChatGPT"), "politeness lands first"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
