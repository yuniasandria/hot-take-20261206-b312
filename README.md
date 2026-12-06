# Hot Take v2 — batch 312

Entry for the make.fun competition `u-pucuys-hot-take-adf310bb` ("Hot Take",
creator pucuys). One line, 1–199 characters: a controversial but true take on
AI coding agents, stated as a single sentence with no hedging.

Line (116 characters):

> The fastest way to ship a bug to production is letting an AI agent write the code and a human rubber-stamp the diff.

Run: `MAKEFUN_OUTPUT_DIR=<dir> python3 main.py` — writes the line to
`<dir>/entry.txt`, byte-identical, no trailing newline.

v1 ("Twelve Broken Tests", batch 295) graded r1 rank 1553 of 1861, score
402916 — outside top 200 and under 600k, so the kill-filter triggered this v2
with a fresh line on a different mechanism (rubber-stamp review of agent code,
not tests).
