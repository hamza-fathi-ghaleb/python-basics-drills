# python-basics-drills 
## 1) YouTube Channel Name Generator ([`01_youtube_channel_generator.py`](01_youtube_channel_generator.py))

A command-line Python script written during the OctuCode Python basics course to practice user input collection, variables, and string concatenation.

### How It Works
- Displays a welcome message in the terminal.
- Prompts the user to enter a `nickname` and the channel's `Purpose` (subject/topic).
- Concatenates both inputs into a formatted channel name suggestion and prints the result.

### Gameplay & Output
The user enters a nickname and channel focus (for example, `Hamzawiq` and `Writing`) and receives a formatted channel name suggestion along with the execution status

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

## 3) Coin Guessing Game ([`03_coin_guessing_game.py`](03_coin_guessing_game.py))

A command-line Python game written during the OctuCode Python basics course to practice `random` generation, conditional branching (`if`/`elif`/`else`), string casing (`.lower()`), and f-strings.

### How It Works
- Lets the player choose between `random.random()` and `random.randint(0, 1)` to toss a virtual coin.
- Prompts the player to guess `heads` or `tails` and normalizes the input to lowercase.
- Maps the random outcome to `heads` or `tails`, compares it with the player's guess, and prints a win or loss message (with an invalid-choice message if neither option `1` nor `2` is entered).

### Gameplay & Output
The player selects toss method `1`, guesses `heads`, and receives a loss message showing that the computer's coin toss result was `tails` along with the execution status.

![Coin Guessing Game execution output](03_coin_guessing_game_output.jpg)

## 4) Island Adventure ([`04_island_adventure.py`](04_island_adventure.py))

A command-line Python text-adventure game written during the OctuCode Python basics course to practice ASCII art, nested conditionals (`if`/`elif`/`else`), and string normalization (`.lower()`).

### How It Works
- Prints an ASCII art scene and a welcome message to the player's island.
- Prompts the player to choose between a `red` or `blue` door (`blue` triggers a crocodile game-over branch; `red` leads to a room with `white`, `black`, and `green` boxes).
- Evaluates the chosen box (`green` unlocks the treasure win message, while other choices lead to hazards or an invalid-choice message).

### Gameplay & Output
The player chooses the `red` door and opens the `Green` box to win the game and find the treasure.

![Island Adventure execution output](04_island_adventure_output.jpg)

## 5) Library & Wishlist Manager ([`05_library_manager.py`](05_library_manager.py))

A command-line Python program written during the OctuCode Python basics course to practice lists (`append`, `remove`, membership checks with `in`), conditionals (`if`/`else`), string normalization (`.lower()`), and formatted output (`f-strings`).

### How It Works
- Builds a personal `library` list by collecting owned book titles and lowercasing inputs.
- Builds a `Wishlist` (`Library_f`) for future books and allows optional skipping on extra entries.
- Moves an acquired wishlist book into `library` (or reports if it is not in the wishlist) and handles donating an owned book from `library` with updated list printouts.

### Gameplay & Output
The user adds `emma` and `dune` to the library, adds `hamlet` to the wishlist, moves `hamlet` into the library (`[]` remaining in the wishlist), and donates `dune`, leaving `['emma', 'hamlet']` in the final library.

![Library & Wishlist Manager execution output](05_library_manager_output.jpg)


## Rock, Paper, Scissors ([rock_paper_scissors.py](rock_paper_scissors.py))

A command-line Python game featuring ASCII hand art, an optional rules screen, random computer selection, and win/loss/draw evaluation.

### Gameplay & Output
The player can request the rules before playing, enter a choice (`rock`, `paper`, or `scissors`), view the ASCII art for both the player and the computer, and see the match outcome.

![Rock, Paper, Scissors execution output](Screenshot_20261217_140352_Chrome.jpg)

