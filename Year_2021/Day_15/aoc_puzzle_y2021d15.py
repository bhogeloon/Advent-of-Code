"""
Year 20xx, Day xx

Problem description: See https://adventofcode.com/2021/day/15

The following classes are being used:
- CavernRisks: 2D grid object. Each item in the grid contains a integer 0..9 
    containing the risk level.
- Path: List object containing tuples of x,y coordinates of the grid items
    in the examined path.

"""

# Imports
from __future__ import annotations
from pprint import pprint
from logging import Logger
from grid import Grid2D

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

class CavernRisks(Grid2D):
    """Each item in the grid contains the Risk Level"""
    def __init__(self, lines:list[str]) -> None:
        super().__init__(
            sizes=(len(lines[0]),len(lines)),
            input_lines = lines,
            int_value = True,
        )

        self.current_path = Path()
        self.total_risk = 0


    def find_least_risk(self, current_point:tuple):
        """Find the path with the least risk and set the total risk"""

        # If current point is already in the path, immediately return
        if current_point in self.current_path:
            return


class Path(list):
    """List containg tuples of coordinates in the path"""


# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    cavern_risks = CavernRisks(lines)

    cavern_risks.find_least_risk((0,0))

    return cavern_risks.total_risk

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
