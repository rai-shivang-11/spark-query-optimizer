from typing import Optional
from dataclasses import dataclass, field

@dataclass
class planNode:
    node_type: str                          # these are type hints
    raw_text: str                           # Normally these do nothing code wise, it just makes the programmer understand which values to expect
    depth: int                              # but dataflows uses these type hints to create the constructor
    codegen_stage: Optional[int] = None     # by default it will revert to None (unsure if None is to be added or not)
    attributes: dict
    children: list
    parent: Optional['planNode'] = field(default=None, repr= False)  # repr = represntation and it set to false to avoid an infinite recursion; field use to assign atributes to object
    estimated_rows: Optional[int] = None
    estimated_size_bytes: Optional[int] = None #these are computed attributes hence set to none by default during initialization

    #This is all we need the constructor and other needed methods are created by dataclass and we'll be able ti use this as a datatpe. Nice concept

    #This would be a N-ary tree data type not a linked list as one node might have multiple children