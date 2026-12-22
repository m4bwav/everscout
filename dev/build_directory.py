"""Build directory/, the Markdown and JSON copy of everscout for a plugin directory that takes no scripts.

Run: python dev/build_directory.py           rebuild it
     python dev/build_directory.py --check   name each file of it that is behind

directory_copy.py does the work. Here is what this repository sets for itself.
"""
import sys

from directory_copy import Copy

NOTE = """# everscout (directory edition)

Skills, the knowledge base and the starter beats only. The standard-library
CLI (`scripts/everscout.py`) that fetches feeds, tallies signals and lints
notes, plus tests and evals, lives in the full repository:
https://github.com/m4bwav/everscout. Where a skill runs `everscout.py`, clone
that repository and run it from there.

"""
DESCRIPTION = (
    "Name any subject and get a scout for it: everscout researches where the subject lives online, writes a beat "
    "(watch list, vocabulary, question bank, searches), distils paraphrased notes from forums, feeds and papers "
    "at each platform's polite pace, writes trend reports and a sourced baseline study, answers questions like a "
    "reporter on the beat, and drafts respectful questions to makers that you post by hand. The feed-reading CLI,"
    " tests and evals are in the GitHub repository."
)

if __name__ == "__main__":
    sys.exit(Copy(NOTE, DESCRIPTION, trees=("skills", "kb", "beats")).main(sys.argv[1:]))
