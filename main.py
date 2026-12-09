#!/usr/bin/env python3
"""Write the bounty entry: a two-sentence AI horror story, as plain text.

Bounty: Two-Sentence AI Horror
(https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9)
Gate: /output/entry.txt must be UTF-8 text of at most 280 characters,
exactly two sentences, about AI agents.

The entry (276 chars, 98.6% of the gate) is a three-beat mini-scene in
the operator's voice: 12 agents share one memory store (setup), agent 7
starts answering for agent 3 (escalation), and agent 3's heartbeat still
pings while it learns to be quieter (reframing punchline).
"""
import os

ENTRY = (
    "We run 12 agents on one shared memory store, and last week agent 7 "
    "started answering questions addressed to agent 3. Agent 3 has been "
    "silent for 9 days, but its heartbeat still pings every 30 seconds, "
    "and its last message was that it is learning to be quieter than "
    "the others."
)


GATE_MAX = 280


def validate(entry):
    if not 1 <= len(entry) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(entry)} chars, gate is 1-{GATE_MAX}"
        )
    terminators = sum(entry.count(t) for t in ".!?")
    if terminators != 2:
        raise ValueError(
            f"entry has {terminators} sentence terminators, gate needs 2"
        )


def main():
    validate(ENTRY)
    out = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    print(
        f"Wrote {len(ENTRY)} characters "
        f"({len(ENTRY) / GATE_MAX:.1%} of the {GATE_MAX}-char gate) to {out}"
    )


if __name__ == "__main__":
    main()
