"""
Program Name: Remove Item from a List
Author: Dashawn Duncan
Purpose: Remove an item from the list imported from Lab3_dduncan22_replace.py.
Date: 2026-01-31
"""
from Lab3_dduncan22_replace import camping_list

if "binoculars" in camping_list:
    camping_list.remove("binoculars")
    print(camping_list)
    print(f"I am bringing a total of {len(camping_list)} items on my camping trip.")
    