## 1. Character Classes (The Bricks)

| Token | Matches | Usage Example Pattern | Target Test String | Extracted Value (group(1)) |
|---|---|---|---|---|
| \w | Alphanumeric & _ | id_(\w+) | "id_user_99" | "user_99" |
| \d | Any single digit | stage_(\d+) | "stage_4" | "4" |
| \s | Any single space/tab | Join\s+(\w+) | "Join Inner" | "Inner" |
| . | Any symbol except newline | type=(.) | "type=%" | "%" |
| \W | Anything except a word character | key(\W) | "key!" | "! `" |
| \D | Anything except a digit | code=(\D+) | "code=ABC" | "ABC" |
| \S | Anything except whitespace | file=(\S+) | "file=data.csv " | "data.csv" |

------------------------------
## 2. Quantifiers (The Counters)

| Token | Meaning | Usage Example Pattern | Target Test String | Extracted Value (group(1)) |
|---|---|---|---|---|
| + | 1 or more (Greedy) | A(\d+)Z | "A12345Z" | "12345" |
| * | 0 or more (Greedy) | X(\d*)Y | "XY" | "" (Empty string, valid match) |
| ? | 0 or 1 (Optional) | col(s)? | "cols" | "s" (Matches "col" or "cols") |
| +? | 1 or more (Lazy) | \[(.+?)\] | "[id], [name]" | "id" (Stops at first ]) |
| *? | 0 or more (Lazy) | \((.*?)\) | "()" | "" (Stops instantly at )) |
| {n} | Exactly n times | (\d{3}) | "12345" | "123" (Stops at 3 digits) |
| {n,m} | Between n and m | (\w{2,4}) | "abcdef" | "abcd" (Takes max limit 4) |

------------------------------
## 3. Anchors & Boundaries (The Fences)

| Token | Meaning | Usage Example Pattern | Target Test String | Match Status / Result |
|---|---|---|---|---|
| ^ | Start of a string | ^Filter | "Filter (x > 1)" | Matches (Line starts with Filter) |
| ^ | Start of a string | ^Filter | " Filter (x > 1)" | Fails (Line starts with spaces) |
| $ | End of a string | \]$ | "FileScan [id]" | Matches (Line ends with ]) |
| $ | End of a string | \]$ | "FileScan [id] " | Fails (Line ends with spaces) |
| \b | Word boundary | \bin\b | "in the house" | Matches "in" |
| \b | Word boundary | \bin\b | "inside the house" | Fails (Stops partial matching) |

------------------------------
## 4. Groups & Sets (The Slicers)

| Syntax | Behavior | Usage Example Pattern | Target Test String | Extracted Value (group(1)) |
|---|---|---|---|---|
| (...) | Capture Group | Format:\s+(\w+) | "Format: parquet" | "parquet" |
| [abc] | Character Set (Any one) | ([a-z]+) | "Row123" | "ow" (Only takes lowercase) |
| [^abc] | Negated Set (Not these) | ([^0-9]+) | "Price: $50" | "Price: $" (Stops at digit) |
| [\w.] | Mixed Set (Token + Symbol) | ([\w.]+) | "default.users" | "default.users" |
| (a|b) | Alternation (OR logic) | (csv|parquet) | "Format: parquet" | "parquet" |

------------------------------
## 5. Escaping Special Characters

| Symbol | How to escape | Usage Example Pattern | Target Test String | Extracted Value (group(1)) |
|---|---|---|---|---|
| [ ] | \[ or \] | \[(\w+)\] | "[id]" | "id" |
| ( ) | \( or \) | \((\w+)\) | "(name)" | "name" |
| . | \. | ([\w.]+)\.db | "analytics.db" | "analytics" |
| \ | \\ (Always use r"") | path=(\\) | "path=\\" | "\" |

------------------------------
## 🚀 Quick Copy-Paste Copybook Patterns

* Extract everything inside square brackets cleanly:
* Pattern: r"\[(.+?)\]"
   * Matches: [any_text_here] ➔ any_text_here
* Extract database table path hierarchies (dots and underscores):
* Pattern: r"([\w.]+)"
   * Matches: production_db.user_profiles ➔ production_db.user_profiles
* Match words with mandatory spacing separation:
* Pattern: r"(\w+)\s+(\w+)"
   * Matches: "SortMergeJoin Inner" ➔ group(1)="SortMergeJoin", group(2)="Inner"