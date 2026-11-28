# we are going to crate the graph 
# first thing ia crate the noe ND AS AND STATED


import os
from typing import TypedDict

class State(TypedDict):
    topic: str
    summary: str

    score: str

# 2 pydaantic approach 

# it is goodat data visyalization as well 
from  pydantic import BaseModel,field_validator


class State (BaseModel):

    topic : str
    score: str
    summary: str= ""

    @field_validator

    def score_positive( cls,v):
        if v < 0:
            raise ValueError("scoe must be positive")
        


# python data classes 

# standard python data classaes 

from dataclasses import dataclass , field

@dataclass

class State:

    topic : str=""

    summary : str=""

    messages: list =field(default_factory=list)


from langgraph.graph import MessagesState


class State (MessagesState):

    user_name: str
    language:str
    






