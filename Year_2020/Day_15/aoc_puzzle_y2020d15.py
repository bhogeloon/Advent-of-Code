"""
Year 2020, Day 15

Problem description: See https://adventofcode.com/2020/day/15

The following class is used:
Game: This class is a dict class. The key is the number spoken and the value
is the last turn it is seen. This way we do not have to keep storing every
turn as only the last seen turn is required.
The last spoken number is stored in a seperate attribute, so it will not
overwrite the value of the last seen turn.

Part 1: Play a game the amount of turns. In each turn, the last occurence
is looked up and if not found the result is 0. At the end, return the result
of the last turn.

Part 2: Exactly the same solution, but with a higher amount of turns. Takes
about 20 seconds to complete.
"""

# Imports
from __future__ import annotations
from pprint import pprint
from logging import Logger
from time import process_time

# Constants

# This is to indicate which line form the input file to take. It can be
# used for the test input. If that line doesn't exist, it will use 0 instead
INPUT_LINE_NR = 0

TURNS_PART1 = 2020
TURNS_PART2 = 30000000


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

class Game(dict):
    '''A dict class representing a game. The key is the number spoken and 
    the value is the turn it was seen last.'''
    def __init__(self, line:str) -> None:
        elements = line.split(',')
        self.last_turn = len(elements)

        for i in range(len(elements)-1):
            self[int(elements[i])] = i + 1

        # The last entry is stored separately as it will be used to search
        # the last time it was seen
        self.last_spoken = int(elements[-1])


    @property
    def age(self) -> int:
        '''From the dict get the last turn that the number is seen'''
        # Check if it has been seen at all
        if self.last_spoken in self.keys():
            # If so, use the last_spoken attribute to find the turn in which
            # this was last found to calculate the amount of turns ago
            age = self.last_turn - self[self.last_spoken]
        else:
            # If not set it to 0
            age = 0

        # pprint(self)
        # print(self.last_spoken, self.last_turn, age)

        return age


    def play_turn(self) -> None:
        '''Play one turn of the game'''
        # Retrieve the age and store it
        age = self.age

        # Add the last_spoken to the dict
        self[self.last_spoken] = self.last_turn
        # Increas turns
        self.last_turn += 1
        # Stor age as last_spoken
        self.last_spoken = age


    def play(self, nr_of_turns: int) -> int:
        '''Play an entire game and return the last value (with index 0)'''
        while self.last_turn < nr_of_turns:
            self.play_turn()

            # Keep track of progress
            if self.last_turn % 1000000 == 0:
                Gv.log.debug(f"{self.last_turn * 100 // nr_of_turns}% completed"
                            f", {int(process_time())} seconds passed")

        return self.last_spoken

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

    # See if INPUT_LINE_NR exists
    if INPUT_LINE_NR >= len(lines):
        input_line_nr = 0
    else:
        input_line_nr = INPUT_LINE_NR

    game = Game(lines[input_line_nr])

    return game.play(TURNS_PART2)

    return 'part_2 ' + __name__


if __name__ == '__main__':
    pass
