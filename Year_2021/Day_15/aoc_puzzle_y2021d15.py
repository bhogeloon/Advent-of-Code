"""
Year 2021, Day 15

Problem description: See https://adventofcode.com/2021/day/15

The following classes are being used:
- CavernRisks: 2D grid object. Each item in the grid contains a integer 0..9 
    containing the risk level.
- Path: List object containing tuples of x,y coordinates of the grid items
    in the examined path.

Part 1: The recurring function find_path does the following:
- Check if this point is already in the current_path. If so, return
- Increase current risk
- Check if current risk level is bigger or equal than the minimal value found to
  this point so far. If so, decrease risk level and return. If not, update this risk level
  and continue
- Check if end point has been reached. If so, update min risk level, decrease current
  risk level and return.
- Add current point to current_path
- Call itself for all neighbors.
- Remove last value of current_path
- Decrease current risk level
- Return

In the end the starting point risk needs to be extracted and that has solves
the puzzle. That takes almost 3 minutes.
As an optimization I tried to keep track of the cost to the end point and if
that is known then it doesn't have to follow the same path again and again.
However, it still takes 3 minutes, so that didn't really have any effect.

Part 2: Reading the input when creating the grid has been changed. A grid
of 5 times the size is now created and the necessarry calculations are
performed. Then finding the solution uses the same function.
This time finding the solution takes over 15 hours. Not very pretty, but at
least the result is correct.
"""

# Imports
from __future__ import annotations
from pprint import pprint
from logging import Logger
from grid import Grid2D
import sys

# Set recurion limit to very very high
sys.setrecursionlimit(10000)

# Constants
MAX_COST = 10000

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
class Risk():
    """Content of one point in the grid. It consists of the risk level
    and the cost_to_start (the current least cost from the start point)"""
    def __init__(self):
        # Keep track of cost to starting point. This can get lower if more
        # paths are discovered
        self.cost_to_start = MAX_COST

        # Set the cost to the endpoint once it has been discovered. If this
        # is set once, then the path does not need to be discovered again.
        self.cost_to_end = -1


class CavernRisks(Grid2D):
    """Each item in the grid contains the Risk Level"""
    def __init__(self, lines:list[str], n_extend = 1) -> None:
        '''Read in the Grid and extend it n_extend times'''
        super().__init__(
            sizes=(n_extend * len(lines[0]), n_extend * len(lines)),
            cell_class = Risk,
        )

        self.risk = self.grid
        self.size_x = self.sizes[0]
        self.size_y = self.sizes[1]
        self.orig_size_x = len(lines[0])
        self.orig_size_y = len(lines)

        for vert_offset in range(n_extend):
            for y in range(self.orig_size_y):
                for hor_offset in range(n_extend):
                    for x in range(self.orig_size_x):
                        level = int(lines[y][x]) + hor_offset + vert_offset
                        # wrap back to lower number
                        level = (level % 10) + (level // 10)
                        self.risk[hor_offset*self.orig_size_x+x,
                            vert_offset*self.orig_size_y+y].level = level

        self.current_path = Path()
        self.total_risk = 0
        self.min_risk = MAX_COST

        # Set end_point
        self.end_point = (self.size_x - 1, self.size_y - 1)
        self.current_risk = 0
        self.end_point_reached = False


    def find_least_risk(self):
        """Find the path with the least risk and set the total risk"""
        # find the path from starting point
        self.find_path((0,0))

        # Extract starting point risk level
        return self.min_risk - self.risk[0][0].level



    def find_path(self, current_point:tuple[int]):
        '''Recursive function to start off finding the next hop
        in the path'''
        x, y = current_point

        # If current point is already in the path, immediately return
        if current_point in self.current_path:
            return self.risk[x,y].cost_to_end

        # Increase current risk level
        self.current_risk += self.risk[x,y].level

        # If the cost to the endpoint already is discovered, the same path
        # does not have to be discovered again.
        if self.risk[x,y].cost_to_end >= 0:
            new_total_risk = self.current_risk + self.risk[x,y].cost_to_end
            if self.min_risk > new_total_risk:
                self.min_risk = new_total_risk

            # Decrease risk level
            self.current_risk -= self.risk[x][y].level
            return self.risk[x,y].cost_to_end

        # Check if current risk is already too big
        if (self.current_risk >= self.risk[x][y].cost_to_start or 
            self.current_risk >= self.min_risk):

            self.current_risk -= self.risk[x][y].level
            return self.risk[x,y].cost_to_end

        # Change cost to this point
        self.risk[x,y].cost_to_start = self.current_risk

        # Check if current point is endpoint
        if current_point == self.end_point:
            self.min_risk = self.current_risk
            self.current_risk -= self.risk[x][y].level
            self.end_point_reached = True
            self.risk[x,y].cost_to_end = 0
            return 0

        # Add current point to path
        self.current_path.append(current_point)

        # Keep track of costs to end
        new_costs_to_end = [self.risk[x,y].cost_to_end]

        # Call myself for all neighbors
        if x > 0:
            new_costs_to_end.append(self.find_path((x-1,y)))
        if x < self.size_x - 1:
            new_costs_to_end.append(self.find_path((x+1,y)))
        if y > 0:
            new_costs_to_end.append(self.find_path((x,y-1)))
        if y < self.size_y - 1:
            new_costs_to_end.append(self.find_path((x,y+1)))

        # Store current cost to endpoint
        self.risk[x,y].cost_to_end = min(new_costs_to_end)

        # Remove current point from list
        self.current_path.pop()

        # Decrease risk level
        self.current_risk -= self.risk[x][y].level

        return self.risk[x,y].cost_to_end


class Path(list[tuple[int]]):
    """List containg tuples of coordinates in the path"""


# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    cavern_risks = CavernRisks(lines)

    return cavern_risks.find_least_risk()

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    cavern_risks = CavernRisks(lines, n_extend=5)

    return cavern_risks.find_least_risk()

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
