"""
Year 2025, Day 3

Problem description: See https://adventofcode.com/2025/day/3

The following classes are used:
- Battery: represents a battery, with a joltage and an index attribute (we
    could probably do without this index attribute, but it makes the code
    a bit easier)
- Bank: A list container class of Battery objects.
    It also has a active1 and active2 attribute pointing to the two active
    batteries.
- Banks: Container class of Bank objects.

Part 1: The way the active1 and active2 are calculated is as follows:
- First take the maximum value of all batteries except the most right one
    (because that one can never be active1). Also note the index value of that
    one.
- Then look at all the batteries with a higher index and take the maximum value
    of that one.
- Then 'glue' those digits together as str variables and turn them into an
    integer again.
At the end, add up all those retrieved joltages.
"""

# Imports
from __future__ import annotations
from pprint import pprint
from logging import Logger

# Constants


# Global variables

class Gv():
    '''Class to store global variables'''

    # Variable that can be used to indicate we're using the test input
    test = False

    # Variable that will be used for holding the logger object
    log = None

    def __init__(self, test: bool, logger: Logger, **kwargs) -> None:
        '''Initialize the global variables'''
        Gv.test = test
        Gv.log = logger


# Classes
class Battery():
    '''Represents a single battery. It has attributes joltage and index
    (the place on the Bank)'''
    def __init__(self, char: str, i: int):
        self.joltage = int(char)
        self.index = i


class Bank(list):
    '''List container class of Battery objects. It also has attributes
    active1 and active2 pointing to the active Battery objects'''
    def __init__(self, line: str):
        for i, char in enumerate(line):
            self.append(Battery(char, i))

        # Set active1 and active2 to None
        self.active1 = None
        self.active2 = None


    def get_joltage(self) -> int:
        '''Get the joltage from this bank'''
        # To get active1, return the left most maximum value (lowest index)
        self.active1 = max(self[:-1], 
                           key=lambda bat: (bat.joltage, -bat.index))

        # To get active2, retrieve the maximum number of all the batteries
        # to the right of active1 (with higher index)
        self.active2 = max(self[self.active1.index+1:], 
                           key=lambda bat: (bat.joltage, -bat.index))

        Gv.log.debug(f"joltage: {self.active1.joltage}{self.active2.joltage}")
        Gv.log.debug(f"indexes: active1: {self.active1.index} "
                     f"active2: {self.active2.index}")

        # Now calculate the joltage by 'glueing' these two together
        return int(str(self.active1.joltage)+str(self.active2.joltage))


class Banks(list):
    '''Container class of Bank objects'''
    def __init__(self, lines: list[str]):
        for line in lines:
            self.append(Bank(line))


    def get_total_joltage(self) -> int:
        '''Get the total amount of joltage from all Banks'''
        return sum([b.get_joltage() for b in self])


# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    banks = Banks(lines)

    return banks.get_total_joltage()

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
