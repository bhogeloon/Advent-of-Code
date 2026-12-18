"""
Year 2026, Day 3

Problem description: See https://adventofcode.com/2026/day/3

The following class is used:
Forest: This is a grid class. Each position contains a tree (True) or not
(False)

Part 1: Walk through the forest from left to right from top to bottom. At each
tree, look for the right for any other tree. If there is a tree, look if there
are corresponding trees the same amount of steps ahead below. If so increase
counter.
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
class Forest(Grid2D):
    '''A forest of trees. The Values of the positions in the forest is 
    either True (there is a tree) or False (there is no tree)'''
    def __init__(self, lines:list[str]):
        self.x_size = len(lines[0])
        self.y_size = len(lines)

        def set_tree( 
            lines=lines,
            x= None,
            y=None,
        ) -> None:
            '''Function to Initialise Forest positions'''
            if lines[y][x] == '#':
                return True
            else:
                return False

        super().__init__(
            sizes=(self.x_size,self.y_size),
            func=set_tree,
        )

        self.forest = self.grid

        # The maximum distance between trees
        self.max_dist = min(self.sizes)


    def get_nr_of_squares(self) -> int:
        '''Get all the squares'''
        nr_of_squares = 0

        # Go through all the positions one by one
        for y in range(self.y_size):
            for x in range(self.x_size):
                # If there is no tree here, don't bother:
                if not self.forest[x,y]:
                    continue

                # Look for a tree on the right
                for right_x in range(x+1, self.max_dist):
                    # If no tree, ignore
                    if not self.forest[right_x,y]:
                        continue

                    distance = right_x - x

                    # Ignore if already to far in the forest
                    if y+distance >= self.y_size:
                        continue

                    # Decide whether this is a square or not
                    if (self.forest[x,y+distance] and 
                        self.forest[right_x,y+distance]):
                        nr_of_squares += 1
                        Gv.log.debug(f"found one on {x}, {y}, dist {distance}")

        return nr_of_squares

# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    forest = Forest(lines)

    return forest.get_nr_of_squares()

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
