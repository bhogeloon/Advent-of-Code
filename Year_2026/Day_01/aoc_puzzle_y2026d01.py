"""
Year 2026, Day 01

Problem description: See https://adventofcode.com/2026/day/1

The following class is used:
ContainerIds: List container class of ids of containers. It has a cntr object in
which the occurences if each id is maintained.

Part 1: Get the top3 most_common ids and multiply them.

"""

# Imports
from __future__ import annotations
from pprint import pprint
from logging import Logger
from collections import Counter
from math import prod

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

class ContainerIds(list):
    '''List container class which contains containerIds'''

    def __init__(self, lines: list[str]):
        # create a counter attribute
        self.cntr = Counter()
        # Add all lines
        for line in lines:
            self.append(int(line))


    def append(self, object):
        # Add an object and update the cntr
        self.cntr.update([object])
        return super().append(object)

    
# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    ids = ContainerIds(lines)

    # Get the 3 most common, turn the result in dict and get the keys and
    # multiply them
    return prod(dict(ids.cntr.most_common(3)).keys())

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    ids = ContainerIds(lines)

    # Get the most_common ordered and then get the last 3. Then turn that into
    # a dict and multiply the keys.
    return prod(dict(ids.cntr.most_common()[-3:]).keys())

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
