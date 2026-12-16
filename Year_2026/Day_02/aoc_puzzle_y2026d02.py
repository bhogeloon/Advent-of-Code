"""
Year 2026, Day 2

Problem description: See https://adventofcode.com/2026/day/2

Classes used:
- Program: A deque class on which we can peel off the characters
- Waypoint: A single waypoint, with a char attribute and a prev and next
    attribute (making it a circular structure)
- Waypoints: A list container class of Waypoint objects. This is made an
    iterator so it can endlessly present the next waypoint in the circular
    structure (I decided this was a nice opportunity to explore the __iter__
    and __next__ functions)

Part 1: Keep going over the Waypoints using a for loop and break out of that
one if we run out of program chars.
The tricky part here is to skip over the first waypoint as then it would
immediately find a match on the 'r' if the program starts with 'r'. The
real input didn't start with that, but one of the examples did.

Part 2: For this we have to bypass the normal popleft function. Instead
it searches the program for the next character which is identical to the current
waypoint char (as that one is by definition the fartest). If that one 
doesn't work, then look for the previous waypoint until it finds a match.
The assumption is made that it has to find a match as there should be no
odd characters in the program.
"""

# Imports
from __future__ import annotations
from pprint import pprint
from logging import Logger
from collections import deque

# Constants
# This is to indicate which line form the input file to take. It can be
# used for the test input. If that line doesn't exist, it will use 0 instead
PROG_LINE_NR = 0

# Repeating Color sequence
COLOR_SEQUENCE = 'roygbv'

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
class Program(deque):
    '''Represents a program. It is a deque of characters'''

    def run(self, waypoints: Waypoints, part=1) -> int:
        '''Run this program using the waypoints object.
        It returns the total steps being made'''
        # Initialise steps with one as we are ignoring the first r
        steps = 1
        current_char = self.get_next_char(waypoints.waypoints[0], part=part)

        # Iterate over all waypoints (this never ends)
        for waypoint in waypoints:
            # Check if current char matches with waypoint
            if current_char == waypoint.char:
                # Break out if program has run out
                if len(self) == 0:
                    break

                # Get next character in program:
                current_char = self.get_next_char(waypoint, part=part)

            # Increase counter
            steps += 1

        return steps


    def get_next_char(self, cur_wp: Waypoint, part=1) -> str:
        '''Get the next character in the program'''
        # In part 1, just use a popleft
        if part == 1:
            return self.popleft()

        # If part 2, find a char in the program that matches the cur_wp
        # or else one before the cur_wp or else one before that one...
        search_wp = cur_wp

        while True:
            # Check if there is a match
            if search_wp.char in self:
                self.remove(search_wp.char)
                return search_wp.char

            # Go to the previous char
            search_wp = search_wp.prev


class Waypoints():
    '''Class which can return a color in the order specified'''
    def __init__(self, color_seq:str):
        self.waypoints = []

        for char in color_seq:
            self.waypoints.append(Waypoint(char))

        # Define neighbors
        for i in range(len(self.waypoints)):
            # Define previous waypoint
            self.waypoints[i].prev = self.waypoints[i-1]
            # Define next waypoint
            self.waypoints[i].next = self.waypoints[(i+1)%len(self.waypoints)]


    def __iter__(self):
        '''Iterator initialisation'''
        # Set initial pointer
        # Ignore the first one as if the program starts with r it should
        # go to the next r!
        self.ptr = self.waypoints[1]
        return self


    def __next__(self):
        '''Return next object in an iteration'''
        self.ptr = self.ptr.next
        return self.ptr.prev


class Waypoint():
    '''Single Waypoint with prev and next neighbor'''
    def __init__(self, char:str):
        self.char = char


# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    # See if PROG_LINE_NR exists
    if PROG_LINE_NR >= len(lines):
        prog_line_nr = 0
    else:
        prog_line_nr = PROG_LINE_NR

    program = Program(lines[prog_line_nr])
    waypoints = Waypoints(COLOR_SEQUENCE)

    return program.run(waypoints)

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    # See if PROG_LINE_NR exists
    if PROG_LINE_NR >= len(lines):
        prog_line_nr = 0
    else:
        prog_line_nr = PROG_LINE_NR

    program = Program(lines[prog_line_nr])
    waypoints = Waypoints(COLOR_SEQUENCE)

    return program.run(waypoints, part=2)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
