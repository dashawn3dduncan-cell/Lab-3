"""
Program Name: Replace Item in a List
Author: Dashawn Duncan
Purpose: Import list from Lab3_dduncan22_add.py and replace an item in it.
Date: 2026-01-31
"""
from Lab3_dduncan22_add import camping_list

target_index = 5
camping_list[target_index] = "binoculars" 
print(camping_list[:target_index])
print(camping_list[target_index])
print(camping_list[target_index + 1:])
