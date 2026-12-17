# Draft notes: the text must read like a panicked message to a boss.
# Draft notes: opening with Boss and sorry sets the scene instantly.
# Draft notes: two hours late is stated plainly, never softened.
# Draft notes: no stock alarm excuse, because the brief punishes that.
# Draft notes: dreaming a full shift is relatable to any oversleeper.
# Draft notes: finishing the dream shift makes waking feel unfair.
# Draft notes: my brain clocked out is the ridiculous punchline.
# Draft notes: clocked out ties the joke back to workplace language.
# Draft notes: the excuse is silly yet a flustered worker might send it.
# Draft notes: short sentences mimic thumbs typing while rushing out.
# Draft notes: On my way reassures the boss instead of only joking.
# Draft notes: twenty-four words stays safely under the twenty-five cap.
# Draft notes: one line only, like a real text, with no sign-off.
# Draft notes: no greeting or name, because panic skips formalities.
# Draft notes: the dream detail is fresher than traffic or a dead phone.
# Draft notes: self-check guards the gate before anything is written.
# Draft notes: word count is checked as well as character count.
# Draft notes: output honours MAKEFUN_OUTPUT_DIR, else /output.
import os

EXCUSE = (
    "Boss, sorry, just woke two hours late. "
    "I dreamt I was at work, finished my shift, "
    "and my brain clocked out. On my way!"
)


def check(text):
    assert text.strip(), "excuse must not be blank"
    assert "\n" not in text, "excuse must be one text message"
    assert 1 <= len(text) <= 180, f"gate is 1-180 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"brief caps at 25 words, got {len(text.split())}"
    assert "boss" in text.lower(), "the text is addressed to the boss"
    assert "two hours late" in text, "the lateness must be explicit"
    text.encode("utf-8")


def main():
    check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {path}: {len(EXCUSE)} chars, {len(EXCUSE.split())} words")


if __name__ == "__main__":
    main()
