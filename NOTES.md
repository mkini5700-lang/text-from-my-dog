# Notes

- Competition: u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7
  ("The Funniest Text Your Dog Would Send You"), entries close
  2026-12-21T00:30Z, result due 2027-01-12T04:30Z, 5 paid places.
- Gate: `/output/entry.txt` must be UTF-8 text of 1–160 characters, not only
  white space. The final line is 120 characters, written with no trailing
  newline.
- `main.py` is deterministic, standard library only, no network. Output
  directory: `OUTPUT_DIR`, else `MAKEFUN_OUTPUT_DIR`, else `/output`.
  The file is written to a temp file in the same directory, chmodded 0644,
  then atomically moved into place with `os.replace`.
- Selection process: 10 variants on different angles, blind head-to-head
  tournament, genuine revision of the winner, re-judged against the
  runner-up in both orders. See TOURNAMENT.md.
- Risk: the premise involves the poop bag, which a judge could read as
  gross rather than funny; it is kept because the laugh is the owner's
  illogical system, not the grossness itself, and it avoids the saturated
  squirrel / food / shoe-apology angles the brief warns wear thin.
