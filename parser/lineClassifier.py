import re
from typing import Tuple


# This file works line by line
# Each pattern: (node_type_string, regex, attribute_extractor_fn)
NODE_PATTERNS = [
    (
        "BroadcastHashJoin",
        re.compile(r"BroadcastHashJoin\s+\[(.+?)\],\s*\[(.+?)\],\s*(\w+)"),        #\[ -> literal braces, () -> without a '\' indicate capture group
        lambda m: {
            "left_keys": [k.strip() for k in m.group(1).split(",")],
            "right_keys": [k.strip() for k in m.group(2).split(",")],
            "join_type": m.group(3),
        }                                                                          # The curly braces are there so that lamba function returns a dictionary
    ),
    (
        "SortMergeJoin",
        re.compile(r"SortMergeJoin\s+\[(.+?)\],\s*\[(.+?)\],\s*(\w+)"),            #\s+ -> 1 or more spaces, \s* -> 0 or more spaces
        lambda m: {
            "left_keys": [k.strip() for k in m.group(1).split(",")],
            "right_keys": [k.strip() for k in m.group(2).split(",")],
            "join_type": m.group(3),
        }
    ),
    (
        "Exchange",
        re.compile(r"Exchange\s+(\w+)\((.+?),\s*(\d+)\)"),
        lambda m: {
            "exchange_type": m.group(1),  # hashpartitioning, roundrobin, etc.
            "partition_key": m.group(2),
            "num_partitions": int(m.group(3)),
        }
    ),
    (
        "FileScan",#.match only looks for the pattern at the start of the string
        re.compile(r"FileScan\s+(\w+)\s+([\w.]+)\[(.+?)\]"),
        lambda m: {
            "format": m.group(1),         # parquet, orc, csv, etc.
            "table": m.group(2),
            "columns": [c.strip() for c in m.group(3).split(",")],
        }
    ),
    (
        "HashAggregate",
        re.compile(r"HashAggregate\(keys=\[(.+?)\],\s*functions=\[(.+?)\]\)"),
        lambda m: {
            "keys": [k.strip() for k in m.group(1).split(",")],
            "functions": [f.strip() for f in m.group(2).split(",")],
        }
    ),
    (
        "Filter",
        re.compile(r"Filter\s+\((.+)\)"),
        lambda m: {"condition": m.group(1)}
    ),
    (
        "BroadcastExchange",
        re.compile(r"BroadcastExchange\s+(\w+)"),
        lambda m: {"mode": m.group(1)}
    ),
]
    
CODEGEN_PREFIX = re.compile(r"^\*\((\d+)\)\s+")

STATS_PATTERN = re.compile(
    r"Statistics\(sizeInBytes=([0-9.]+)\s*([KMGT]?B),\s*rowCount=(\d+)"
)

SIZE_MULTIPLIERS = {"B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3, "TB": 1024**4}

def lineClassifier(raw: str) -> Tuple[str, Optional[int], dict]:
    """Returns (node_type, codegen_stage, attributes)."""
    # strip the tree connector characters
    stripped = raw.lstrip(" +-")                                                            #removes any leading ' ', '+', or '-' from the left side of the string

    # extract codegen stage
    codegen_stage = None
    cg_match = CODEGEN_PREFIX.match(stripped)                                               #.match only looks for the pattern at the start of the string 
    if cg_match:
        codegen_stage = int(cg_match.group(1))
        stripped = stripped[cg_match.end():]                                                #.end() returns the index just after the macth ends, hence it ius used for slicing
    
    # extract stats - stats come in a different line in explain('cost') output, need to rethink the logic
    # estimated_rows = None
    # estimated_size_bytes = None
    # estimate_match = STATS_PATTERN.search(stripped)
    # if estimate_match:
    #     estimated_rows = int(estimate_match.group(3))
    #     estimated_bytes = float(estimate_match.group(1))
    #     estimated_unit = estimate_match.group(2)

    #     estimated_size_bytes = estimated_bytes * SIZE_MULTIPLIERS.get(estimated_bytes,1)

    for node_type, pattern, extractor in NODE_PATTERNS:
        m = pattern.search(stripped)                                                        #.search only looks for the pattern anywhere in the string
        if m:
            return node_type, codegen_stage, extractor(m)     

    # if no pattern is found, return the first word
    first_word = stripped.split("(")[0].split("[")[0].strip()                               #extracts the first before any paranthesis if no match is found
    return first_word or "Unknown", codegen_stage, {}                

