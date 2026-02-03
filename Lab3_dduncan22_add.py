"""
Program Name: Add to a List
Author: Dashawn Duncan
Purpose: Import list from Lab3_dduncan22_list.py and add an item to it.
Date: 2026-01-31
"""

from Lab3_dduncan22_list import camping_list

camping_list.extend(["battery pack", "bear spray", "compass", "hiking boots", "map"])
camping_list.sort(reverse=True)
print(camping_list)