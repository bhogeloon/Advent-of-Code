"""
Year 2020, Day 15

Problem description: See https://adventofcode.com/2020/day/15

The following class is used:
Game: This class is a deque class, with the last played turn on the left.
It is initially being filled with the starting numbers

Part 1: Play a game the amount of turns. In each turn, the last occurence
is looked up and if not found the result is 0. At the end, return the result
of the last turn.
"""

# Imports
from __future__ import annotations
from pprint import pprint
from logging import Logger
from collections import deque

# Constants

# This is to indicate which line form the input file to take. It can be
# used for the test input. If that line doesn't exist, it will use 0 instead
INPUT_LINE_NR = 0

TURNS_PART1 = 2020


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

class Game(deque[int]):
    '''A deque class representing a game'''
    def __init__(self, line:str) -> None:
        elements = line.split(',')
        # Build the start numbers; the last one on the left
        self.extendleft(int(nr) for nr in elements)


    @property
    def last_turn(self) -> int:
        '''This returns the amount of turns being played'''
        return len(self)


    @property
    def age(self) -> int:
        '''This calculates when the last element (on index 0) is re-occurring'''
        last_element = self[0]

        # Get the first position of the element, starting at index 1
        # If not found set age on 0
        try:
            age = self.index(last_element, 1)
        except ValueError:
            age = 0

        return age


    def play_turn(self) -> None:
        '''Play one turn of the game'''
        self.appendleft(self.age)


    def play(self, nr_of_turns: int) -> int:
        '''Play an entire game and return the last value (with index 0)'''
        while self.last_turn < nr_of_turns:
            self.play_turn()

        return self[0]


# Functions


# Main functions
def get_solution_part1(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 1 solution'''

    Gv(**kwargs)

    # See if INPUT_LINE_NR exists
    if INPUT_LINE_NR >= len(lines):
        input_line_nr = 0
    else:
        input_line_nr = INPUT_LINE_NR

    game = Game(lines[input_line_nr])

    return game.play(TURNS_PART1)

    return 'part_1 ' + __name__


def get_solution_part2(lines: list[str], *args, **kwargs) -> int:
    '''Main function for the part 2 solution'''

    Gv(**kwargs)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
