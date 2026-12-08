"""
Year 2026, Day 01

Problem description: See https://adventofcode.com/2026/day/1

<Include solution description>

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

    return prod(dict(ids.cntr.most_common(3)).keys())

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
