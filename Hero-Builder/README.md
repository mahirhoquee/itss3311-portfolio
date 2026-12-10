# Hero Builder Part 3

## What it does
This program simulates a battle between a hero and
an enemy. It calculates damage, average damage per
round, and whether the hero earned enough experience
to level up. It also handles invalid inputs, missing
save files, and division by zero. I included four
test functions to check that the program works as
intended.

## How to run
Open hero_builder.py in VS Code and run the program.
Enter a hero level between 1 and 20 and the number
of rounds fought. If there is no saved hero, the
program will automatically use a guest hero.

## Screenshot
![Hero Builder](screenshot.png)

## Discussion Prompt
When should code raise an exception, and when
should it use an assertion?

Exceptions should be used when a program encounters a problem
that could occur during normal use, such as someone entering an 
invalid number. Assertions are more useful for identifying mistakes
within the program itself.
In my Hero Builder, I raised a
ValueError when the user entered an invalid level
and used an assertion to make sure damage could
never be negative. Both help make software more
reliable.
