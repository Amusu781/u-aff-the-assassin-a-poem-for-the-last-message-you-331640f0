#!/usr/bin/env python3
"""Write one original poem, "Drafts", to /output/entry.txt.

The program writes only the poem: no extra files, no network.
The poem is original work, drafted and shaped with AI assistance.
"""

import os
import shutil

OUTPUT_DIR = "/output"
ENTRY_FILE = "entry.txt"

# The gate requires /output/entry.txt to be UTF-8 text of 1-1000 chars.
POEM = """Drafts

At 2:14 the screen was the only light in the room,
and your name was already typed in the bar —
just the first letter, the way the phone finishes
what my thumb is too tired to say.

I wrote it eleven times.
I miss you. I'm sorry. Did the rain reach you?
Each version shorter than the last, each one true
for about a second, until the cursor blinked
and asked me, again, what I actually meant.

Send stayed green the whole night.
I watched it the way you watch a door
you've already decided not to knock on —
thumb hovering, heart doing the maths
of what three words would cost us both.

At 3% the phone gave up first.
The draft folded itself into the dark
with all the others, unsent, unjudged,
still warm from being held so long.

Now every morning I type your first letter
into every search bar I open,
and let the phone finish the sentence
I still haven't learned how to send.
"""


def main() -> None:
    output_dir = OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, ENTRY_FILE)
    # One trailing newline closes the final line; the poem text itself
    # is written verbatim, with no extra content before or after it.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
