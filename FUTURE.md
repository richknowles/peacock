# Peacock — Future Improvements

## v1.1.6 Candidates

- [ ] Add `<<<` herestring to `_SHELL_OPS` detection (minor — no security risk since no shell is involved, but completeness)
- [ ] Add `<<<` herestring test to `test_execute_command.py`
- [ ] Add `$VAR` detection test (currently not detected but harmless — `shlex.split` doesn't expand)
- [ ] Consider `~~` (home expansion) detection for completeness (currently passed literally — no risk)

## Code Review Notes (Oz, Dec 2, 2026)

v1.1.5 review verdict: **SHIP IT** ✅
- Clean security hardening with `shlex` + `punctuation_chars=True`
- Proper quoting awareness (operators in quotes allowed)
- Command substitution detection (backticks + `$(cmd)` + `$`/`(` adjacency)
- Good test coverage (10 tests)
- Clean error messages with fix instructions

No bugs found. All items above are completeness/polish, not vulnerabilities.
