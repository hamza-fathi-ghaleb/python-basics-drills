# python-basics-drills

## 1) YouTube Channel Name Generator ([`01_youtube_channel_generator.py`](01_youtube_channel_generator.py))

A command-line Python script written during the OctuCode Python basics course to practice user input collection, variables, and string concatenation.

### How It Works
- Displays a welcome message in the terminal.
- Prompts the user to enter a `nickname` and the channel's `Purpose` (subject/topic).
- Concatenates both inputs into a formatted channel name suggestion and prints the result.

### Gameplay & Output
The user enters a nickname and channel focus (for example, `Hamzawiq` and `Writing`) and receives a formatted channel name suggestion along with the execution status.

![YouTube Channel Name Generator execution output](01_youtube_channel_generator_output.jpg)

## 2) Time Converter ([`02_time_converter.py`](02_time_converter.py))

A command-line Python script written during the OctuCode Python basics course to practice type conversion, integer division (`//`), modulo (`%`), and string concatenation.

### How It Works
- Prompts the user to enter a total number of seconds and converts it to an integer.
- Calculates hours, remaining minutes, and remaining seconds using `//` and `%`.
- Formats and prints the total duration in hours, minutes, and seconds.

### Gameplay & Output
The user enters a duration in seconds (for example, `10000`) and receives the breakdown (`2 hours and 46 minutes and 40 seconds long`) along with the execution status.

![Time Converter execution output](02_time_converter_output.jpg)

## 3) Area & Cost Calculator ([`03_area_cost_calculator.py`](03_area_cost_calculator.py))

A command-line Python script written during the OctuCode Python basics course to practice `float` conversion, arithmetic multiplication, `str` conversion, and string concatenation.

### How It Works
- Prompts the user for length, width, and price per meter, then converts the inputs to floating-point numbers.
- Computes total area (`length * width`) and total cost (`area * price_per_meter`).
- Converts both results back to strings and prints the area and total cost.

### Gameplay & Output
The user enters 5 for length, 4 for width, and 20 for price per meter, receiving `The total area is: 20.0` and `Give the guy: $400.0` along with the execution status.


![Area & Cost Calculator execution output](03_area_cost_calculator_output.jpg)

## 4) Yemeni Card & Age Eligibility ([`04_yemeni_card_eligibility.py`](04_yemeni_card_eligibility.py))

A command-line Python script written during the OctuCode Python basics course to practice nested conditionals (`if`/`elif`/`else`), string normalization (`.lower()`), and f-strings.

### How It Works
- Asks whether the user is Yemeni (`yes` or `no`) and normalizes the answer to lowercase.
- When the answer is `yes`, checks if the user is above 18 to grant eligibility, show the age requirement, or report an unrecognized input.
- Handles `no` responses and unexpected inputs with clear feedback messages.

### Gameplay & Output
The user answers eligibility questions step by step and receives the corresponding branch message based on nationality, age, and input validity.

![Yemeni Card & Age Eligibility execution output](04_yemeni_card_eligibility_output.jpg)

## 5) Coin Guessing Game ([`05_coin_guessing_game.py`](05_coin_guessing_game.py))

A command-line Python game written during the OctuCode Python basics course to practice `random` generation, conditional branching (`if`/`elif`/`else`), string casing (`.lower()`), and f-strings.

### How It Works
- Lets the player choose between `random.random()` and `random.randint(0, 1)` to toss a virtual coin.
- Prompts the player to guess `heads` or `tails` and normalizes the input to lowercase.
- Maps the random outcome to `heads` or `tails`, compares it with the player's guess, and prints a win or loss message (with an invalid-choice message if neither option `1` nor `2` is entered).

### Gameplay & Output
The player selects toss method `1`, guesses `heads`, and receives a loss message showing that the computer's coin toss result was `tails` along with the execution status.

![Coin Guessing Game execution output](05_coin_guessing_game_output.jpg)

## 6) Island Adventure ([`06_island_adventure.py`](06_island_adventure.py))

A command-line Python text-adventure game written during the OctuCode Python basics course to practice ASCII art, nested conditionals (`if`/`elif`/`else`), and string normalization (`.lower()`).

### How It Works
- Prints an ASCII art scene and a welcome message to the player's island.
- Prompts the player to choose between a `red` or `blue` door (`blue` triggers a crocodile game-over branch; `red` leads to a room with `white`, `black`, and `green` boxes).
- Evaluates the chosen box (`green` unlocks the treasure win message, while other choices lead to hazards or an invalid-choice message).

### Gameplay & Output
The player chooses the `red` door and opens the `Green` box to win the game and find the treasure.

![Island Adventure execution output](06_island_adventure_output.jpg)

## 7) Whose Wallet? ([`07_whose_wallet.py`](07_whose_wallet.py))

A command-line Python script written during the OctuCode Python basics course to practice `.split()`, `len()`, list indexing, `random.randint()`, and f-strings.

### How It Works
- Prompts the user to enter comma-separated names and splits them into a list.
- Counts the participants with `len()`, picks a random index with `random.randint()`, and selects the corresponding name.
- Prints the selected payer along with the participant count and chosen random index.

### Gameplay & Output
The user enters a comma-separated list of names and receives the randomly selected person to pay along with the index and count details.

![Whose Wallet? execution output](07_whose_wallet_output.jpg)

## 8) Library & Wishlist Manager ([`08_library_manager.py`](08_library_manager.py))

A command-line Python program written during the OctuCode Python basics course to practice lists (`append`, `remove`, membership checks with `in`), conditionals (`if`/`else`), string normalization (`.lower()`), and formatted output (`f-strings`).

### How It Works
- Builds a personal `library` list by collecting owned book titles and lowercasing inputs.
- Builds a `Wishlist` (`Library_f`) for future books and allows optional skipping on extra entries.
- Moves an acquired wishlist book into `library` (or reports if it is not in the wishlist) and handles donating an owned book from `library` with updated list printouts.

### Gameplay & Output
The user adds `emma` and `dune` to the library, adds `hamlet` to the wishlist, moves `hamlet` into the library (`[]` remaining in the wishlist), and donates `dune`, leaving `['emma', 'hamlet']` in the final library.

![Library & Wishlist Manager execution output](08_library_manager_output.jpg)

## 9) Place the Rabbit ([`09_place_the_rabbit.py`](09_place_the_rabbit.py))

A command-line Python script written during the OctuCode Python basics course to practice nested lists (3x3 grid), string index access, list `remove()` and `insert()`, and multiline f-string output.

### How It Works
- Initializes a 3x3 grid of clover emojis (`🍀`) and prints the three rows.
- Reads a two-digit row-and-column input, converts both digits to zero-based indices (`- 1`), and places the rabbit (`🐇`) in the target cell.
- Prints the updated 3x3 grid after placing the rabbit.

### Gameplay & Output
The user views the initial 3x3 grid, enters a row and column position, and sees the updated grid with the rabbit placed in the chosen spot.

![Place the Rabbit execution output](09_place_the_rabbit_output.jpg)

## 10) Rock, Paper, Scissors ([`10_rock_paper_scissors.py`](10_rock_paper_scissors.py))

A command-line Python game featuring ASCII hand art, an optional rules screen, random computer selection, and win/loss/draw evaluation.

### How It Works
- Offers an optional rules/help prompt before starting the round.
- Reads the player's choice (`rock`, `paper`, or `scissors`), normalizes it to lowercase, and selects the computer's choice randomly.
- Displays ASCII hand art for both choices and prints the match outcome (draw, win, or loss).

### Gameplay & Output
The player can request the rules before playing, enter a choice (`rock`, `paper`, or `scissors`), view the ASCII art for both the player and the computer, and see the match outcome.

![Rock, Paper, Scissors execution output](10_rock_paper_scissors_output.jpg)

## 11) Daily Task Tracker ([`11_daily_task_tracker.py`](11_daily_task_tracker.py))

A command-line Python script written during the OctuCode Python basics course to practice `.split(", ")`, `for` loops, conditionals (`if`/`else`), list `.append()`, and multiline `f-string` summaries.

### How It Works
- Prompts the user to enter today's tasks separated by a comma and splits them into a list.
- Iterates over each task, asks whether it is finished (`yes` or `no`), and appends it to either `success` or `ongoing`.
- Optionally displays a formatted summary of completed and ongoing tasks.

### Gameplay & Output
The user enters four tasks (`Writing the homework`, `Helping my father`, `Buying household needs`, and `Learn a new skill in Python`), marks two as done and two as ongoing, and views the grouped progress report.

![Daily Task Tracker execution output](11_daily_task_tracker_output.jpg)

## 12) iShop Calculator ([`12_ishop_calculator.py`](12_ishop_calculator.py))

A command-line Python script written during the OctuCode Python basics course to practice `for` loops with `range()`, `float` price inputs, parallel lists (`.append()`), conditional prompts (`.lower()`), and `sum()`.

### How It Works
- Welcomes the user to the `iShop calculator` and asks how many items are in the basket.
- Loops through each item to collect its name and price, storing them in `items` and `price_of_items`.
- Optionally displays the full list of basket items and calculates the total cost with `sum()`.

### Gameplay & Output
The user enters `4` items (`apples` at `$1`, `oranges` at `$0.5`, `book` at `$0.5`, and `chicken` at `$3`), views the full basket list, and sees the total cost of `5.0 $` along with the execution status.

![iShop Calculator execution output](12_ishop_calculator_output.jpg)


