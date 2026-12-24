"""One-line excuse from a router that heard too much.

Craft notes for this entry, kept with the code on purpose:

The premise inverts the usual complaint. People blame the router for a
dropped call, so the router answers as the only party who was actually
paying attention to the conversation. It did not fail; it intervened.

The trigger phrase does the scene-setting for free. Four words from a
boss, the corporate throat-clearing that precedes a dressing-down,
tell the reader exactly what kind of call this was and exactly how it
was going to end. No job title, no meeting invite, no backstory: the
quoted phrase is the whole office, compressed.

The router's defence is framed as a refusal, not an apology. Routers
in these jokes usually plead bandwidth or sulk about placement. This
one has standards. It will carry packets all day, but it draws a line
at broadcasting humiliation, and it states that line flatly, the way
a bouncer states a dress code.

"Public execution" escalates the stakes past anything the boss
intended, which is where the laugh lives: the punishment is wildly
out of proportion to a scolding about an email thread, yet anyone who
has sat through that call recognises the proportion as emotionally
accurate. The exaggeration is the honesty.

The final two characters carry the device voice. A resolution tag
belongs to spec sheets and streaming menus, so ending on it snaps the
sentence back from metaphor to machine. The router is not being
poetic; it is reporting a format it declines to support. That deadpan
drop, from execution to picture quality, is the punchline landing.

Word economy matters at this length. Every clause either names the
crime, names the culprit, or delivers the verdict. There is no second
joke competing for the last beat, and nothing after the tag, because
anything after the tag would explain it.

The emotional register stays dry throughout. The router cares, but it
would never say so; it expresses care as policy. That restraint is
what separates a rescuer from a mascot.

Revision pass: an earlier draft ended on the execution alone, which
read as the narrator's metaphor rather than the router's. Adding the
resolution tag gave the machine the last word, and trimming the setup
to a single quoted phrase kept the verdict, not the office politics,
as the thing the reader walks away quoting.
"""

import os

ENTRY = (
    "I dropped your call because your boss said 'per my last email,' "
    "and I refuse to stream a public execution in 4K."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY), "characters")


if __name__ == "__main__":
    main()
