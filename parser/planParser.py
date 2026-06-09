from .planNode import planNode
from .lineClassifier import lineClassifier
from .depthMeasurer import depthMeasurer
from typing import Tuple

def planParser(explain_output: str):
    lines = explain_output.splitlines()

    physical_start = None

    for i, l in enumerate(lines):
        if l.strip().startswith('== Physical Plan =='):
            physical_start = i+1
            break
    
    if not physical_start: return None 

    plan = []

    for plan_lines in lines[physical_start:]:
        if plan_lines.strip().startswith('=='):
            break
        if plan_lines.strip():
            plan.append(plan_lines)

    if not plan: return None

    root = None

    stack: list[Tuple[int,planNode]] = []                                      # stack to link nodes during creation

    for raw_lines in plan:
        depth = depthMeasurer(raw_lines)
        node, codegen, attrs = lineClassifier(raw_lines)

        node = planNode(
            node_type= node,
            raw_text= raw_lines,
            depth= depth,
            codegen_stage= codegen,
            attributes= attrs,
            children= []
        )

        if not stack:                                                           # root assignment, this happens only once
            root = node
            stack.append((depth, node))
        else:
            while len(stack) > 1 and stack[-1][0] >= depth:                     # removes elements of same or higher depth to find the parent
                stack.pop()                                                         
            
            parent= stack[-1][1]                                                # take the node from the last stack tuple
            node.parent = parent
            parent.children.append(node)
            stack.append((depth,node))
    
    return root