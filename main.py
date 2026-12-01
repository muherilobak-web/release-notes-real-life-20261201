# Release note for the "just one more episode before bed" habit: the changelog
# voice reports it like a software bug — a bedtime plan that quietly overruns
# until 3:12 a.m. — and the embarrassing punchline lands last: you sat through
# the full credits of a show you don't even like.

# The setup builds the bug report first so the reader expects a dry fix,
# then the funniest line — sitting through a show you don't even like —
# lands last, where a punchline has the most room to sting. The concrete
# details do the tailoring: 3:12 a.m. is not "late", it is a specific
# overshoot past midnight that only a bedtime-episode habit produces, and
# "credits included" only makes sense if the joke is about watching, not
# about a software release. Swap in any other habit and both details stop
# fitting, which is exactly what keeps this note tied to this one.

ENTRY = "v2.4.1 \u2014 Fixed: 'just one more episode before bed' now runs until 3:12 a.m., credits included, for a show you don't even like."

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
