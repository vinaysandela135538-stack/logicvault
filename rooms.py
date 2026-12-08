"""User-defined module containing the room functions for LogicVault."""
import os
import random

CLUE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clues.txt")

WORD_POOL = ["key", "door", "lamp", "vault", "lock", "chain", "torch",
             "stone", "mirror", "candle", "gear", "bolt", "rope", "coin"]

RIGHT_TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]


class QuitGame(Exception):
    """Raised when the player types 'quit'."""


def get_input(prompt):
    """Show a prompt, return the answer. Typing 'quit' raises QuitGame."""
    try:
        text = input(prompt + "\n>> ").strip()
    except (EOFError, KeyboardInterrupt):
        raise QuitGame
    if text.lower() == "quit":
        raise QuitGame
    return text


def wrong(player, message="Wrong."):
    player.add_penalty()
    print(f"{message} 10-second penalty.")


def ask_number(player, question, answer):
    """Keep asking until the player enters the correct integer."""
    while True:
        text = get_input(question)
        try:
            value = int(text)
        except ValueError:
            wrong(player, "Invalid input. Enter a number.")
            continue
        if value == answer:
            print("Door opened!")
            return
        wrong(player)


# ---------------- Room 1: Prime Door ----------------
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def next_prime(n):
    n += 1
    while not is_prime(n):
        n += 1
    return n


def room1(player):
    n = random.randint(10, 100)
    ask_number(player, f"ROOM 1: Enter the next prime number after {n}.",
               next_prime(n))


# ---------------- Room 2: Fibonacci Lock ----------------
def fibonacci(n):
    """Recursive Fibonacci: fib(1) = fib(2) = 1."""
    if n <= 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def room2(player):
    start = random.randint(1, 8)
    shown = [fibonacci(i) for i in range(start, start + 6)]
    answer = fibonacci(start + 6)
    sequence = ", ".join(str(x) for x in shown)
    ask_number(player, f"ROOM 2: {sequence}, ?", answer)


# ---------------- Room 3: Triangle Gate ----------------
def is_right_angled(t):
    a, b, c = sorted(t)
    return a * a + b * b == c * c


def make_wrong_triple():
    while True:
        a = random.randint(3, 15)
        b = random.randint(a, 20)
        c = random.randint(b + 1, a + b - 1)
        if not is_right_angled((a, b, c)):
            return (a, b, c)


def room3(player):
    base = random.choice(RIGHT_TRIPLES)
    k = random.randint(1, 2)
    right = tuple(x * k for x in base)
    options = [right]
    while len(options) < 3:
        t = make_wrong_triple()
        if t not in options:
            options.append(t)
    random.shuffle(options)
    letters = ["A", "B", "C"]
    correct = letters[options.index(right)]
    shown = "  ".join(f"{l}. {o}" for l, o in zip(letters, options))
    question = f"ROOM 3: Which is a right-angled triangle?\n{shown}"
    while True:
        text = get_input(question).upper()
        if text not in letters:
            wrong(player, "Invalid input. Choose A, B or C.")
        elif text == correct:
            print("Door opened!")
            return
        else:
            wrong(player)


# ---------------- Room 4: Secret File ----------------
def generate_clue_file():
    """Write random words: exactly one appears 3 times, others 1 or 2."""
    words = random.sample(WORD_POOL, random.randint(4, 6))
    text_words = [words[0]] * 3
    for w in words[1:]:
        text_words += [w] * random.choice([1, 2])
    random.shuffle(text_words)
    with open(CLUE_FILE, "w") as f:
        f.write(" ".join(text_words))


def count_words(text):
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts


def read_clue():
    """Read the clue file; recreate it if missing or invalid."""
    for _ in range(2):
        try:
            with open(CLUE_FILE, "r") as f:
                text = f.read()
            counts = count_words(text)
            threes = [w for w, c in counts.items() if c == 3]
            if len(threes) == 1:
                return text.strip(), threes[0]
        except (FileNotFoundError, OSError):
            pass
        generate_clue_file()
    raise RuntimeError("Could not create the clue file.")


def room4(player):
    generate_clue_file()          # new clue every game
    text, answer = read_clue()
    question = (f"ROOM 4: The file contains: {text}\n"
                "Which word appears exactly three times?")
    while True:
        guess = get_input(question).lower()
        if not guess.isalpha():
            wrong(player, "Invalid input. Enter a single word.")
        elif guess == answer:
            return
        else:
            wrong(player)
