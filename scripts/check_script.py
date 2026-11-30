#!/usr/bin/env python3
"""Proofread a Shorts voice-over script.

Usage: python3 check_script.py script.txt [--wps 4.0] [--max-seconds 70]

The script is plain text. One sentence per line is best; prose is split on . ! ?
Prints FAIL / WARN lines and a summary. Exit code 1 if anything FAILs, else 0.
Standard library only.
"""
import argparse
import re
import sys
from collections import Counter

CRUTCH = {"but", "so", "now", "secretly", "actually", "just", "really", "basically", "literally"}
HEDGES = ["might", "maybe", "perhaps", "probably", "we don't know", "i think", "i guess", "kind of", "sort of",
          "possibly", "could be"]
STOP = {
    "the", "a", "an", "and", "or", "of", "to", "in", "on", "it", "is", "you", "your", "that", "this", "for", "with",
    "at", "be", "as", "if", "its", "it's", "are", "was", "by", "from", "they", "them", "their", "he", "she", "his",
    "her", "into", "out", "up", "one", "not", "no", "can", "will", "all", "every", "then", "than", "what", "when",
    "so", "but", "do", "does", "has", "have", "get", "gets", "i", "we", "my", "me", "there", "just",
}
ROMAN = re.compile(r"\b(?:II|III|IV|V|VI|VII|VIII|IX|X)\b")
GREETING = re.compile(r"^(hey|hi|hello|what's up|welcome|today|in this video)\b", re.I)


def sentences(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if len(lines) > 1:
        out = []
        for l in lines:
            parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", l) if p.strip()]
            out.extend(parts)
        return out
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p.strip()]


def words(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9',.%-]*", s)


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--wps", type=float, default=4.0, help="voice pace in words per second (default 4.0)")
    ap.add_argument("--max-seconds", type=float, default=70.0)
    a = ap.parse_args()

    text = open(a.file, encoding="utf-8").read()
    sents = sentences(text)
    if not sents:
        print("FAIL empty script")
        return 1
    fails, warns = [], []

    total = sum(len(words(s)) for s in sents)
    secs = total / a.wps

    # Hook
    hook = sents[0]
    hw = len(words(hook))
    if GREETING.search(hook):
        fails.append(f'hook opens with a greeting/intro: "{hook}"')
    if hw > 16:
        warns.append(f"hook is {hw} words; the shocking part should land in the first ~12")
    spelled = r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|hundred|thousand|million|billion|half|double|twice)\b"
    if not re.search(r"\d|never|always|secretly|only|every|nobody|zero|impossible|perfect|rarest|hardest|fastest|exactly", hook, re.I) \
            and not re.search(spelled, hook, re.I):
        warns.append("hook has no number and no strong claim word; is there a curiosity gap?")

    # Openers
    openers = [norm(words(s)[0]) if words(s) else "" for s in sents]
    for i in range(1, len(sents)):
        if openers[i] and openers[i] == openers[i - 1]:
            fails.append(f'sentences {i} and {i+1} both start with "{openers[i]}"')
    crutch_counts = Counter(o for o in openers if o in CRUTCH)
    for w, n in crutch_counts.items():
        if n > 2:
            fails.append(f'"{w}" opens {n} sentences (max 2)')
    all_words = [norm(w) for s in sents for w in words(s)]
    for w in CRUTCH - {"but", "so", "now"}:
        n = all_words.count(w)
        if n > 2:
            warns.append(f'crutch word "{w}" used {n} times')

    # Repeats inside a sentence, hedges, numerals, long sentences
    for i, s in enumerate(sents, 1):
        ws = [norm(w) for w in words(s)]
        c = Counter(w for w in ws if w and w not in STOP and len(w) > 2 and not w.isdigit())
        for w, n in c.items():
            if n > 1:
                warns.append(f'sentence {i} repeats "{w}": "{s}"')
        low = " " + s.lower() + " "
        for h in HEDGES:
            if re.search(r"\b" + re.escape(h) + r"\b", low):
                fails.append(f'sentence {i} hedges ("{h}"): "{s}"')
        if ROMAN.search(s):
            warns.append(f'sentence {i} has a Roman numeral; spell it out for the voice ("Fortune Three"): "{s}"')
        if len(ws) > 22:
            warns.append(f"sentence {i} is {len(ws)} words; split it")

    if secs > a.max_seconds:
        fails.append(f"{secs:.0f} s at {a.wps} words/s is over the {a.max_seconds:.0f} s limit")
    if sents[-1].lower().rstrip(".!") in {"subscribe", "like and subscribe"} or re.search(r"\bsubscribe\b", sents[-1], re.I):
        warns.append("the ending asks for a subscribe; end on the twist or punchline instead")

    for f in fails:
        print("FAIL", f)
    for w in warns:
        print("WARN", w)
    print(f"\n{len(sents)} sentences, {total} words, ~{secs:.1f} s at {a.wps} words/s. "
          f"{len(fails)} FAIL, {len(warns)} WARN.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
