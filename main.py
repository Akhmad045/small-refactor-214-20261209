#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — funniest AI-agent commit message.

Bounty: "Small Refactor, 214 Files, One Line"
Slug:   u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7
Pot:    $2 (winner takes all: 1st $2.00)
Gate:   /output/entry.txt UTF-8, 1-140 characters, not whitespace-only.
Judge:  pairwise, z-ai/glm-5.3-flash. Criteria in order:
  1. one single-line commit message from an AI agent about a "small
     refactor" that touched 214 files
  2. genuinely funny: earns a laugh on a single reading rather than
     being merely clever or cute
  3. mines the gap between "small refactor" and 214 files, playing the
     understatement against the scale of the change
  4. sounds like a commit subject line an AI agent would really write,
     so the joke comes out of that voice rather than sitting on top
  5. economical: every word earns its place, cutting any would weaken
     the line

12 drafted variants (pairwise-compared against the judge brief):
  V1  "refactor: deleted one unused function; 213 files attended the
       funeral"                                            [PICKED]
  V2  "refactor: renamed one function; the other 213 files updated
       their resumes"
  V3  "chore: small refactor, 214 files; the diff is 98% the same
       line, moved"
  V4  "refactor: moved a comma; 213 files moved with it, out of
       respect"
  V5  "refactor: one-line change, 214 files; the line was
       load-bearing, the files were witnesses"
  V6  "chore: renamed one constant; 213 files agreed it was time"
  V7  "refactor: fixed a typo in 214 files; the typo has filed a
       complaint"
  V8  "chore: small refactor; 214 files changed, and every one of
       them was already perfect"
  V9  "refactor: renamed 'utils' to 'utils2'; 213 files are still
       processing the news"
  V10 "refactor: tidied the codebase; 214 files, one of them mine"
  V11 "chore: small refactor, 214 files; the PR description is longer
       than the change"
  V12 "refactor: 214 files, net change zero lines; the code is now
       tidier in a way no one can measure"

Why V1 wins the pairwise comparison:
  - On subject, commit voice (criteria 1, 4): V1 is a commit subject
    an agent would really write - scope, deadpan change description,
    semicolon, consequence. V11 (PR description longer than the change)
    is meta-commentary about the process, not a commit line about the
    refactor; V10 ("one of them mine") is a riddle the log reader has
    to decode.
  - Genuinely funny (criterion 2): V1 stages a scene - a funeral for
    one deleted unused function, attended by 213 files. The image is
    absurd and visual on first reading. V2 (resumes) and V9 (processing
    the news) are cute personifications but the joke is the image
    alone; V8 ("already perfect") is a shrug with no scene at all.
  - Mines the gap (criterion 3): the understatement ("deleted one
    unused function") against the scale (213 mourners) is the whole
    joke, and the funeral ceremony matches the scale - 213 attendees
    is a crowd, which is exactly what 214 files is. V4 ("out of
    respect") and V6 ("agreed it was time") mine the same gap but
    restate the field's well-worn "213 followed along" structure; V1
    gives the 213 a new job (mourners), not the same one. V3 (98% the
    same line, moved) mines the gap with a diff stat instead of a
    scene, and a stat is clever rather than funny.
  - Economical (criterion 5): V1 is 69 characters; "deleted one unused
    function" (the smallness), "213 files" (the scale), "attended the
    funeral" (the turn) - cut any word and the line weakens. V5
    ("load-bearing... witnesses", 86 chars) needs two metaphors to do
    the same job; V12 (95 chars) explains its own joke ("in a way no
    one can measure").
  - Net: V1 beats every other variant on the first criterion where
    they differ - a staged scene over a bare stat or shrug (V3/V8),
    a fresh image for the 213 over the repeated "followed along"
    structure (V4/V6), and a commit-voice line over meta-commentary
    (V11) and riddles (V10).

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line - no trailing newline - to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = "refactor: deleted one unused function; 213 files attended the funeral"

# The 11 drafted variants that were NOT picked (V2-V12 in the header).
# The self-test asserts the submitted line is none of them: a guard
# against accidentally submitting a rejected draft.
NON_PICKED = (
    "refactor: renamed one function; the other 213 files updated "
    "their résumés",
    "chore: small refactor, 214 files; the diff is 98% the same "
    "line, moved",
    "refactor: moved a comma; 213 files moved with it, out of respect",
    "refactor: one-line change, 214 files; the line was load-bearing, "
    "the files were witnesses",
    "chore: renamed one constant; 213 files agreed it was time",
    "refactor: fixed a typo in 214 files; the typo has filed a "
    "complaint",
    "chore: small refactor; 214 files changed, and every one of them "
    "was already perfect",
    "refactor: renamed 'utils' to 'utils2'; 213 files are still "
    "processing the news",
    "refactor: tidied the codebase; 214 files, one of them mine",
    "chore: small refactor, 214 files; the PR description is longer "
    "than the change",
    "refactor: 214 files, net change zero lines; the code is now "
    "tidier in a way no one can measure",
)

MAX_CHARS = 140


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    # Commit voice about the small refactor touching 214 files: the
    # scope prefix, the small change, and the 213 other files.
    if not text.startswith("refactor:"):
        errors.append("output does not read as a refactor commit subject")
    if "213" not in text:
        errors.append("output does not name the other 213 files")
    # The picked line must be the picked line: it must not match any
    # of the 11 drafted variants that were rejected in the comparison.
    if text in NON_PICKED:
        errors.append("output matches a rejected draft variant")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the small-refactor entry line.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
