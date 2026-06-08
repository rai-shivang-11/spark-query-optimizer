## Advanced String & Regex Parsing:

## Q1: In the pattern BroadcastHashJoin\s+\[...\]\s*, why use \s+ first and \s* later?

* Answer: It comes down to whether a space is mandatory or optional.
* \s+ (One or more): Used between words (like BroadcastHashJoin [id]). A space must exist here to separate the keyword from the data, otherwise, the log line would be malformed.
   * \s* (Zero or more): Used around structural symbols (like commas or brackets: ], [). Database logs are often inconsistently formatted. Using \s* ensures the parser smoothly handles both tightly packed lines (],[) and spaced-out lines (, [) without crashing. [1] 

## Q2: How do you match a literal backslash (\) in a Python Regex?

* Answer: Because the backslash is an escape character for both Python strings and regex engines, you must escape it.
* With Raw Strings (r"\\"): Highly recommended. Python ignores the backslash, meaning you only need to write two backslashes to escape it once for the regex engine.
   * With Regular Strings ("\\\\"): Requires four backslashes. Python collapses the four down to two, and the regex engine collapses those two down to one literal backslash. [2, 3, 4, 5, 6] 

## Q3: What does the pattern r"FileScan\s+(\w+)\s+([\w.]+)\[(.+?)\]" do?

* Answer: It breaks down a file scanning log line into three isolated capture groups:
1. (\w+): Captures the file type format (e.g., parquet, csv).
   2. ([\w.]+): Captures the multi-part table name, allowing letters, numbers, and literal periods (e.g., default.users).
   3. \[(.+?)\]: Uses a lazy, non-greedy match to isolate everything cleanly inside the square brackets (e.g., column names like id, name, age).

## Q4: Isn't the carat symbol (^) used for negation?

* Answer: Yes, but only when it is inside square brackets [^...]. Its meaning changes completely based on placement:
* Outside Brackets (^File): Acts as a positional anchor meaning "Start of the line." The line must begin with that exact pattern.
   * Inside Brackets ([^0-9]): Acts as a logical operator meaning "Not / Negative." It matches any character except the ones listed in the set. [7, 8, 9, 10, 11] 

## Q5: How does the code stripped.split("(")[0].split("[")[0].strip() work?

* Answer: It is a chained, fail-safe mechanism designed to extract a clean operation name when no specific regex rules match. It executes left to right:
1. .split("(")[0]: Splinters the string at the first open parenthesis and throws away everything to the right of it.
   2. .split("[")[0]: Takes that result, splinters it at the first open square bracket, and throws away everything to the right of it.
   3. .strip(): Shaves off any lingering trailing or leading spaces.
* Result: A messy line like "SkewJoin(hint='left')" becomes a clean "SkewJoin". [12, 13, 14, 15] 

## Q6: How does cg_match.end() slice or remove a prefix from a string?

* Answer: A Python regex match object acts like an index ruler tracking character positions. The .end() method returns the integer index of the first character immediately following the match.
* If a line starts with a 5-character prefix like *(1) , the match spans from index 0 to 4.
   * Calling cg_match.end() returns 5.
   * Running stripped[cg_match.end():] translates to stripped[5:], which slices off the first 5 characters and keeps everything from index 5 to the end of the string. [16, 17, 18] 