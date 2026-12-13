"""Ten Seconds: one-line entry for make.fun.

The program writes exactly one line - ten seconds versus an afternoon of putting it off - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 81 UTF-8 characters, inside the 1-120 gate.
"""
import os

LINE = 'My AI coworker does in ten seconds what used to take me all afternoon to put off.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
