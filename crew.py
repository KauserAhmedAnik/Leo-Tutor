# inspect_crewai.py

import inspect

from crewai import Agent, Task, Crew, LLM

print("=" * 80)
print("Agent")
print(inspect.signature(Agent))

print("=" * 80)
print("Task")
print(inspect.signature(Task))

print("=" * 80)
print("Crew")
print(inspect.signature(Crew))

print("=" * 80)
print("LLM")
print(inspect.signature(LLM))