"""
Year 2025, Day 2

Problem description: See https://adventofcode.com/2025/day/2

The following classes are being used:
- Id: a single Id containing an integer value
- IdRange: Represents a range of Ids. Only the start value end the end value
    are stored as attributes, so the object does not contain the Ids itself.
- IdRanges: List container object of IdRange objects.

Part 1: Go through all IdRange objects and examine each Id object within the
range. Convert it into a string and if the first half is equal to the second
half of the string, the Id is invalid. Store all the values in a list and
in the end report the sum of the list.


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
class Id():
    '''This class represents a single Id. It has an attribute called value'''
    def __init__(self, value=0):
        self.value=value


    def is_invalid(self) -> bool:
        '''Returns True of the id is invalid'''
        id_str = str(self.value)

        # Check if it has an even length
        if len(id_str) % 2 == 1:
            return False

        half_len = len(id_str) // 2

        first_half_str = id_str[:half_len]
        second_half_str = id_str[half_len:]

        return first_half_str == second_half_str


class IdRange():
    '''This represents a range of Ids. It only has a start Id value and an end 
    Id value.
    It doesn't actually contain all the Ids itself.
    '''
    def __init__(self, range_str:str):
        (start_str,end_str) = range_str.split('-')
        self.start_id_val = int(start_str)
        self.end_id_val = int(end_str)


    def collect_invalid_ids(self) -> list[Id]:
        '''Get all invalid ids in this list'''
        invalid_ids = []

        for id_value in range(self.start_id_val, self.end_id_val+1):
            id = Id(id_value)

            if id.is_invalid():
                invalid_ids.append(id.value)

        return invalid_ids


class IdRanges(list):
    '''A list of IdRange objects'''
    def __init__(self, line:str):
        range_strs = line.split(',')

        for range_str in range_strs:
            self.append(IdRange(range_str))


    def collect_invalid_ids(self) -> list[Id]:
        '''Collect all invalid ids and return this list'''
        invalid_ids = []

        for id_range in self:
            invalid_ids.extend(id_range.collect_invalid_ids())

        return invalid_ids


# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    id_ranges = IdRanges(lines[0])
    invalid_ids = id_ranges.collect_invalid_ids()

    return sum(list(invalid_ids))

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
