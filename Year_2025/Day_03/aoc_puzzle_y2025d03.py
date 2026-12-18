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

Part 2: Now we need active1..active12 attributes, which is a bit silly.
So in turn it is calculated now is with a for loop, so the number of
batteries is dynamic. The logic remains the same: each time looking for the
maximum, ignoring the ones on the right which are not possible and starting at 
the right of the last battery.
This solution is now applied also for part 1.
"""

# Imports
from __future__ import annotations
from pprint import pprint
from logging import Logger

# Constants
NR_OF_BATS_PART1 = 2
NR_OF_BATS_PART2 = 12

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
    '''List container class of Battery objects.'''
    def __init__(self, line: str):
        for i, char in enumerate(line):
            self.append(Battery(char, i))


    def get_joltage(self, nr_of_bats) -> int:
        '''Get the joltage from this bank'''
        # Keep track of string of battery joltages
        total_joltage_str = ''

        # The index of from where to start the search
        start_index = 0

        # Get all the maximum values
        for n in range(nr_of_bats):
            Gv.log.debug(f"last_index: {start_index}, "
                         f"total joltage: {total_joltage_str}")

            # If last occurence, search until the end
            if n == nr_of_bats - 1:
                max_bat = max(self[start_index:], 
                            key=lambda bat: (bat.joltage, -bat.index))
            else:
                max_bat = max(self[start_index:-(nr_of_bats-n-1)], 
                            key=lambda bat: (bat.joltage, -bat.index))

            start_index= max_bat.index + 1
            total_joltage_str += str(max_bat.joltage)


        # Now return the integer value of the joltage
        return int(total_joltage_str)


class Banks(list):
    '''Container class of Bank objects'''
    def __init__(self, lines: list[str]):
        for line in lines:
            self.append(Bank(line))


    def get_total_joltage(self, nr_of_bats) -> int:
        '''Get the total amount of joltage from all Banks'''
        return sum([b.get_joltage(nr_of_bats) for b in self])


# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    banks = Banks(lines)

    return banks.get_total_joltage(NR_OF_BATS_PART1)

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    banks = Banks(lines)

    return banks.get_total_joltage(NR_OF_BATS_PART2)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
