# Idea notes — json-cleanup-sprint

Contest: judged text, 1–1000 chars. The text is a Node.js 22 program
(stdlib only): read a JSON array of objects from stdin, keep the first
record per `id`, sort survivors by ascending numeric id, write the JSON
array to stdout preserving every field. Judging: correctness first, then
efficiency, then clarity.

## Candidates considered

1. **Map + sort (chosen).** `fs.readFileSync(0, 'utf8')` reads stdin in
   one pass (efficient for large input), a `Map` keyed by id keeps the
   first record per id in O(n), then one O(n log n) sort. Clear,
   commented sparingly, ~800 chars — comfortably inside the gate with
   room for explanatory comments, which the clarity criterion rewards.

2. **Plain object as the seen-set.** `seen[record.id]` coerces ids to
   string keys; works, but negative/huge ids and prototype keys make it
   subtly riskier and less clear than a Map. Rejected.

3. **Set + filter.** Keep a `Set` of seen ids and `filter` the array,
   then sort. Equivalent complexity and arguably as clear, but allocates
   an intermediate array and splits the "first wins" logic across two
   structures; the Map expresses first-wins in one place. Close second.

4. **Sort first, then dedupe adjacent.** Sorting first destroys input
   order, so "first record per id" would need original indices carried
   along — more code, more chances to get first-wins wrong. Rejected.

5. **Streaming stdin (`process.stdin` chunks / readline).** The input is
   a single JSON array, so it must be fully buffered before parsing
   anyway; streaming adds code without saving memory. `readFileSync(0)`
   is the efficient, simple choice. Rejected.

6. **Subtraction comparator `(a, b) => a.id - b.id`.** Sign is actually
   preserved for safe integers, but the comparison form
   `a.id < b.id ? -1 : ...` is obviously exact and reads as intentional
   numeric ordering (negatives first). Chosen for correctness clarity.

Edge cases handled: empty array (and empty/whitespace stdin) → `[]`;
duplicates with different payloads → first wins; negative ids sort
numerically before positives; all fields (nested objects/arrays,
unicode, nulls) preserved via untouched record objects.
