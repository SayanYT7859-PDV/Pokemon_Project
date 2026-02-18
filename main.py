import random
import time
import os

# --- COLORAMA SETUP ---
# colorama lets us print colored text in the terminal
# Fore = text color, Back = background color, Style = bold/reset
from colorama import init, Fore, Back, Style
os.system("")  # Enable ANSI escape code processing on Windows terminals
init(autoreset=True, convert=True)  # convert=True forces Win32 API colors on Windows

# --- COLOR MAPPING ---
# Maps each Pokemon type to a colorama foreground color
# Used throughout the game to color names, moves, and UI elements
type_colors = {
    "fire":     Fore.RED,
    "water":    Fore.BLUE,
    "grass":    Fore.GREEN,
    "electric": Fore.YELLOW,
    "bug":      Fore.GREEN,
    "poison":   Fore.MAGENTA,
    "normal":   Fore.WHITE,
    "flying":   Fore.CYAN,
    "rock":     Fore.YELLOW,
    "ground":   Fore.YELLOW,
    "psychic":  Fore.MAGENTA,
    "ghost":    Fore.LIGHTBLUE_EX,
    "fairy":    Fore.LIGHTMAGENTA_EX,
}

# --- UI COLOR CONSTANTS ---
# These are reusable strings for coloring borders, menus, and text
BORDER_COLOR = Fore.CYAN
TITLE_COLOR  = Fore.YELLOW + Style.BRIGHT
MENU_COLOR   = Fore.WHITE + Style.BRIGHT
PROMPT_COLOR = Fore.GREEN
ERROR_COLOR  = Fore.RED
HEAL_COLOR   = Fore.GREEN + Style.BRIGHT
FAINT_COLOR  = Fore.RED + Style.BRIGHT
SUPER_EFF    = Fore.YELLOW + Style.BRIGHT
NOT_EFF      = Fore.WHITE
CATCH_COLOR  = Fore.MAGENTA + Style.BRIGHT
WIN_COLOR    = Fore.CYAN + Style.BRIGHT
RESET        = Style.RESET_ALL

# --- HELPER: CLEAR SCREEN ---
# os.system("cls") clears the terminal on Windows
# This makes transitions between menus/battles look clean
clear = lambda: os.system("cls")

# --- HELPER: TYPEWRITER EFFECT ---
# Prints text one character at a time for dramatic effect
# Uses a for loop over the string + time.sleep for delay
# end="" prevents newline after each character, flush=True forces immediate display
# This is just: for loop + string + time.sleep — all in syllabus
def typewrite(text, delay=0.03):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()  # newline at the end

# ============================================================
#                   POKEMON DATABASE
# ============================================================
# Each Pokemon entry is a dictionary template used to create
# new instances. Keys:
#   name     - display name
#   type     - element type(s), separated by "/" if dual-type
#   max_hp   - maximum hit points
#   hp       - current hit points (starts equal to max_hp)
#   xp       - experience points (starts at 0)
#   level    - current level (starts at 1)
#   moveset  - dictionary of moves, each with damage and type
#   art      - multi-line ASCII art string for visual display
#   desc     - short description for the Pokedex
# ============================================================

pokemon_db = {

    # ----------------------------------------------------------
    #  STARTER #1: PIKACHU (Electric)
    # ----------------------------------------------------------
    "pikachu": {
        "name": "Pikachu",
        "type": "electric",
        "max_hp": 35,
        "hp": 35,
        "xp": 0,
        "level": 1,
        "moveset": {
            "thunder shock": {"damage": 10, "type": "electric"},
            "quick attack":  {"damage": 15, "type": "normal"}
        },
        "desc": "A Mouse Pokemon. It stores electricity in its cheeks and releases it in lightning-based attacks.",
        "art": """
               Pokemon: Pikachu
              Type: Electric  |  #025

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⠿⠛⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⡸⠁⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⡀⢀⠀⠀⠀⠀⠀⠀⢀⠔⠋⠁⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⠇⠀⠀⢰⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⠤⠒⠊⠉⠉⠁⣽⣿⣿⡿⠋⠀⠀⠀⠀⣠⠖⠁⠀⠀⠈⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⢀⠇⢀⣀⣀⣀⣀⣀⠀⠀⠀⢀⡠⠔⠊⠁⠀⠀⠀⠀⠀⠀⢠⣿⡿⠋⠁⠀⠀⠀⣠⠞⠁⠀⠀⠀⠀⠀⡄⠀
⠀⠀⠀⠀⠀⠀⠀⢸⣀⠴⠋⠉⠁⠀⠀⠀⠀⠀⠉⠙⠖⠉⠀⠀⠀⠀⠀⠀⠀⠀⣀⠴⠛⠁⠀⠀⠀⠀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⢠⠀
⠀⠀⠀⠀⠀⠀⢀⠞⠁⠀⠀⠀⠀⠀⠀⣾⢙⣶⡄⠀⠀⠰⢤⣠⡤⠤⠔⠒⠂⠉⠀⠀⠀⠀⠀⠀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⠀
⠀⠀⠀⠀⠀⠀⣮⣞⣹⠀⠀⠀⠀⠀⠀⠙⠿⠿⠃⠀⠀⠀⠀⠈⢳⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠜⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠼⠃
⠀⠀⠀⠀⠀⢰⠛⠿⠁⣈⣀⣀⣀⣤⠀⠀⠀⢠⠖⠒⠲⡄⠀⠀⠀⡆⠀⠀⠀⠀⠀⠀⠀⢰⠧⠤⠔⠂⠐⠈⠈⠀⠀⠀⣠⠔⠊⠁⠀⠀
⠀⠀⠀⠀⢠⡟⣇⠀⠉⢿⣿⣿⣿⣿⠀⠀⠀⢯⡐⠲⣠⡇⠀⠀⠀⢳⠀⠀⠀⠀⠀⠀⠀⠘⡄⠀⠀⠀⠀⠀⠀⣠⠔⠋⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠸⣦⡟⠀⠀⠈⢿⠟⠛⢻⠀⠀⠀⠀⠙⠚⠋⠀⠀⠀⠀⠀⢇⠀⠀⠀⠀⠀⠀⠀⠘⡄⠀⠀⠀⠔⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠹⣄⠀⠀⠀⠀⠳⣄⡼⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⡀⠈⢆⠀⠀⠀⠀⠀⠀⠀⠹⡀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣀⠬⠷⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡴⠚⠃⠢⢄⠀⠈⢣⡀⠀⠀⠀⠀⠀⢀⡽⠀⠀⢸⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⣤⠔⠊⠁⠀⠀⠀⠈⠳⠀⠀⣀⠀⠀⠀⠀⠀⠀⠀⢿⠁⠀⠀⠀⠈⠀⠀⠘⡿⢆⠀⠀⣠⠔⠉⠀⠀⣀⠜⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠐⡏⠸⠀⠀⠀⠀⠀⠀⠀⢢⠀⠈⠳⢄⣀⠀⠀⠀⠀⠈⢧⡀⠀⠀⠀⣀⡀⠀⠀⠀⠱⡈⠣⡀⠀⢠⠚⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠻⠦⢤⣀⠀⠀⠀⠀⠀⠀⢣⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠛⠤⠼⠛⠁⠀⠀⠀⠀⠘⣆⠙⢶⣿⣷⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠉⠉⠙⠒⠒⠒⠒⢣⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠿⠳⣾⣿⣿⡿⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⡉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⠿⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡴⠋⡘⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠱⡀⠀⠀⠀⣀⡤⠔⠲⣶⣆⣀⡀⠀⠐⠤⠤⠔⠒⠉⠀⣰⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠒⠤⣥⠤⢴⠚⠉⠀⠀⠀⠈⠉⠒⠂⠤⠤⢤⡤⠞⢻⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣾⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢧⣀⣸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢋⡁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⢿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """

    },

    # ----------------------------------------------------------
    #  STARTER #2: BULBASAUR (Grass/Poison)
    # ----------------------------------------------------------
    "bulbasaur": {
        "name": "Bulbasaur",
        "type": "grass/poison",
        "max_hp": 45,
        "hp": 45,
        "xp": 0,
        "level": 1,
        "moveset": {
            "vine whip":    {"damage": 10, "type": "grass"},
            "quick attack": {"damage": 15, "type": "normal"}
        },
        "desc": "A Seed Pokemon. A strange seed was planted on its back at birth. It grows as Bulbasaur grows.",
        "art": """
               Pokemon: Bulbasaur
              Type: Grass/Poison  |  #001

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⠉⢳⠴⢲⠂⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⠤⠤⠤⠤⠤⠤⠤⠤⠤⠖⠊⠀⣠⠎⠀⡞⢹⠏⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡴⠊⠁⠀⠀⠀⠀⠀⢀⡠⠤⠄⠀⠀⠀⠁⠀⠀⢀⠀⢸⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⠤⠤⠄⣀⠀⠀⠀⠀⢀⣌⠀⠀⠀⠀⠀⢀⣠⣆⡁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠘⡄⠀⠀⠀⠀
⠀⠀⠀⠀⡴⠁⠀⠀⠐⠛⠉⠁⠀⠀⣉⠉⠉⠉⠑⠒⠉⠁⠀⠀⢸⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢧⠀⠱⡀⠀⠀⠀
⠀⠀⠀⢰⣥⠆⠀⠀⠀⣠⣴⣶⣿⣿⣿⠟⠀⠀⠀⠀⠀⠀⠀⠀⠀⢇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⡆⠀⠑⡄⠀⠀
⠀⠀⢀⡜⠁⠀⠀⢀⠀⠻⣿⣿⣿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⠀⠀⠸⡀⠀
⠀⢀⣮⢖⣧⢠⠀⣿⠇⠀⠀⠁⠀⠀⠀⠠⠀⢀⣠⣴⣤⡀⠀⠀⠀⠈⡗⢄⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⢱⠀
⠀⣼⠃⣼⣿⠘⠀⠀⠀⢠⣶⣿⡆⠀⠀⠁⣠⠊⣸⣿⣿⣿⡄⠀⠀⠀⡇⠀⢑⣄⠀⠀⠀⠀⠀⠀⢠⠃⠀⠀⠸⡆
⠀⣿⢰⣿⣿⠀⠀⠀⠀⠙⠻⠿⠁⠀⠀⠠⠁⠀⣿⣿⣿⣿⡇⠀⠀⠀⠇⠀⢻⣿⣷⣦⣀⡀⣀⠠⠋⠀⠀⠀⢀⡇
⠈⠉⠺⠿⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⢿⣿⣿⣿⠇⠀⠀⠀⠀⠀⠈⢿⣿⣿⣿⣿⢦⡀⠀⠀⠀⠀⡸⠀
⠘⣟⠦⢀⠀⠀⢠⠀⠀⡠⠀⠀⠀⠀⠀⠀⠉⠉⠉⠉⠁⣀⠔⠀⠀⠀⠀⠀⠀⠀⠛⠻⠟⠋⠀⠙⢦⠀⣠⠜⠀⠀
⠀⠈⠑⠤⡙⠳⣶⣦⣤⣤⣤⣤⣤⣤⣤⣤⣴⣶⡶⠞⠁⠀⠀⣠⠖⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠈⢯⠁⠀⠀⠀
⠀⠀⠀⠀⠈⢳⠤⣙⡻⠿⣿⣿⣿⣿⡿⠿⠛⠉⠀⢀⣀⡤⡚⠁⠀⠀⠀⠀⠀⠀⣧⠖⣁⣤⣦⠀⠀⠈⢇⠀⠀⠀
⠀⠀⠀⠀⠀⢸⠀⢀⣩⣍⠓⠒⣒⠒⠒⠒⠒⠊⠉⠁⢀⡟⠀⠀⣾⣷⠀⠀⠀⠀⠏⢴⣿⣿⣿⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠘⣶⣿⣿⣿⠀⠀⠈⠒⢄⣀⡀⠀⠀⠀⣼⣶⣿⡇⠈⠋⠀⠀⠀⡼⠀⠈⠻⣿⡿⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠹⡿⠿⠋⠀⠀⠀⠀⡜⠁⠈⢯⡀⢺⣿⣿⣿⠃⠀⠀⠀⢀⣼⣇⠀⠀⠀⠀⠀⠀⠀⠀⡞⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣿⣦⣄⣠⣀⣠⠞⠀⠀⠀⠈⠛⣿⡛⠛⠁⠀⠀⠀⣠⠊⠀⠈⢦⣄⣀⣀⣀⣀⢀⡼⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⠛⠉⠀⠀⠀⠀⠀⠀⠘⠛⠿⣿⠷⡾⠗⠊⠁⠀⠀⠀⠈⠉⠙⠛⠛⠛⠉⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  STARTER #3: CHARMANDER (Fire)
    # ----------------------------------------------------------
    "charmander": {
        "name": "Charmander",
        "type": "fire",
        "max_hp": 39,
        "hp": 39,
        "xp": 0,
        "level": 1,
        "moveset": {
            "ember":   {"damage": 10, "type": "fire"},
            "scratch": {"damage": 15, "type": "normal"}
        },
        "desc": "A Lizard Pokemon. The flame on its tail indicates its life force. If healthy, the flame burns brightly.",
        "art": """
               Pokemon: Charmander
              Type: Fire  |  #004

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠤⠤⠤⢄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⡠⠞⠉⠀⠀⠀⠀⠀⠈⠑⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣼⡇⠀⠀⠀⠀⠀⠀⣠⣄⠀⠈⢣⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣸⣿⠁⠀⠀⠀⠀⠀⠀⡸⢛⣷⡀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⡿⠋⠀⠀⠀⠀⠀⠀⢰⣷⣾⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢀⡞⠁⠀⠀⠀⠀⠀⠀⠀⠀⢸⡿⠿⢏⡏⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⣾⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠋⠁⠀⡈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠘⣦⡀⠐⠂⠠⠴⠀⠀⠀⠀⠀⠀⠀⣀⡴⠀⢧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣤⢀⠀⠀⠀
⠀⢰⠦⣄⠈⢿⣶⡶⠤⠤⠤⠔⠒⠒⣶⠒⡫⢋⡄⠀⢸⠀⠀⠀⠀⢀⣀⠤⣤⠀⠀⠀⠀⠀⢀⡞⠉⠛⢆⠀⠀
⢰⡟⢷⠂⠉⠚⠿⣿⣄⣀⣀⣀⣠⣴⣛⣯⠔⠋⠀⠠⠼⠦⠔⠒⠊⠁⠠⡶⢧⡄⠀⠀⠀⠀⠸⣧⠀⡀⠈⣿⠀
⠀⠙⢮⡀⠀⠀⠀⠈⠉⡖⠛⠋⠉⠉⠁⠈⠳⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⣥⠞⠁⠀⠀⠀⠀⠀⡏⠿⢧⢀⠈⡆
⠀⠀⠀⠙⢄⠀⠀⠀⡼⠁⠀⠀⠀⠀⠀⠀⠀⠘⣆⠀⠀⠀⠀⠀⠀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⣇⠀⠸⣯⠀⡿
⠀⠀⠀⠀⠀⠓⢄⣠⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣆⠀⠐⠒⢖⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⡀⠀⠉⣶⡇
⠀⠀⠀⠀⠀⠀⠀⢹⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⡄⠀⠀⠈⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠣⣴⢦⠞⠁
⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢣⠀⠀⠀⠸⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡎⢸⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠸⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⢇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡜⠀⠸⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢱⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⢸⡀⠀⠀⠀⠀⠀⠀⠀⣀⠜⠁⢀⡇⠀⠀
⠀⠀⠀⠀⠀⠀⠀⡠⠚⢳⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠤⠤⢤⣸⠓⠢⠄⢀⠀⠤⠔⠊⠁⠀⠀⡼⠀⠀⠀
⠀⠀⠀⠀⠀⢀⠎⠀⠀⠀⠱⣄⠀⠀⠀⠀⠀⠀⠀⢀⡇⠀⠀⠀⠀⢸⡀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡜⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢸⡀⠀⠀⠀⠀⠈⠑⠦⣀⠀⠀⠀⣠⠞⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⢀⡠⠊⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢳⡄⠀⠀⠀⠀⠀⢀⡜⠉⠉⠛⢧⠀⠀⠀⠀⠀⠀⣸⠥⣄⣀⣀⣀⠠⠖⠉⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢀⣀⡴⠊⠁⠀⠀⠀⠀⠀⠀⠸⡄⠀⠀⠀⢸⠇⠀⠀⠀⢀⣴⡃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢿⣿⣷⣦⣀⣀⣀⡀⠤⠤⠤⠚⠁⠀⠀⠀⢸⡤⢤⡤⢤⡴⢤⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠑⠾⡷⠞⠿⠊⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  STARTER #4: SQUIRTLE (Water)
    # ----------------------------------------------------------
    "squirtle": {
        "name": "Squirtle",
        "type": "water",
        "max_hp": 44,
        "hp": 44,
        "xp": 0,
        "level": 1,
        "moveset": {
            "water gun": {"damage": 10, "type": "water"},
            "tackle":    {"damage": 15, "type": "normal"}
        },
        "desc": "A Tiny Turtle Pokemon. It shelters itself in its shell, then strikes back with bursts of water.",
        "art": """
               Pokemon: Squirtle
              Type: Water  |  #007

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⡶⠞⠛⠛⠉⠉⠛⠛⠳⢦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣠⡾⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⢷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣼⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣄⠀⢹⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣼⠃⠀⠀⣠⡖⢠⠀⠀⠀⠀⠀⠀⠀⠀⣧⣼⣷⠀⢿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⡟⠀⠀⢠⢿⣷⣶⡇⠀⠀⠀⠀⠀⠀⠀⡿⣿⡿⠀⠘⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣇⠀⠀⢸⠸⠻⡿⠇⠀⠀⠀⠀⠀⠀⠀⠐⠒⠈⢀⠀⢹⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⢀⣄⡀⣿⠀⠀⠀⠁⠀⠉⠁⢀⣀⣀⣀⣄⣤⠴⢶⣶⣿⡏⠀⣸⣃⣀⣤⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣠⣾⠉⠛⠛⠦⠤⣄⡀⢿⡋⠉⠉⠁⠀⠀⠉⠁⠀⠀⢈⡟⢀⡼⠛⠉⠉⠉⠉⠉⠛⢷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣿⠀⠀⠀⠀⠀⠀⠀⠉⠛⢷⣦⣀⠀⣀⣠⠤⠖⠒⠒⢛⣛⣻⣷⡖⣀⡀⠀⠀⠀⠀⠀⢹⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣿⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⡋⢉⣠⠴⠖⠚⠉⠉⠁⠉⠻⣍⣹⣶⣦⣀⡀⠀⠀⣸⣷⠶⠶⠶⠶⢦⣤⣴⣦⡀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠈⠙⠳⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣉⣀⠀⠀⠀⠀⣀⣠⠤⠖⠛⠙⢿⣄⠈⠉⠙⠻⢿⣇⠀⠀⠀⠀⢠⠟⠀⠘⠛⠻⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠈⠛⢦⣄⡀⠀⠀⠀⠀⣠⣏⡉⠉⠉⠉⢉⡿⠟⠒⠒⠤⣄⡀⠀⠉⢦⡀⠀⠀⠀⠉⢧⠀⠀⠀⠋⠀⠀⠀⠀⠀⠉⢻⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠉⠛⢷⣶⣿⣿⣭⣭⡉⠑⢦⣴⠃⠀⠀⠀⠀⠀⠀⣙⣦⣠⣄⡹⢦⣀⠀⠀⠈⢧⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣁⣀⣠⣤⣄⣀⡀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⣿⣆⠘⡇⠀⠀⠀⠀⣶⠶⠞⠉⠛⠋⠘⣇⠀⠈⠳⢦⡀⠘⡆⠀⠀⠀⠀⠀⠀⠀⣰⠟⠋⠁⠀⠀⠀⠉⠙⠳⣤⡀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣿⣿⣿⡄⣧⠀⠀⠀⠀⣇⠀⠀⠀⠀⠀⠀⢻⠀⠀⠀⠀⠙⠳⡿⣶⣶⣤⣀⣀⣠⡴⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢷⡄⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⣿⣿⣷⡘⢧⡀⠀⠀⢿⠀⠀⠀⠀⠀⠀⣼⠀⢀⣠⣤⣄⡼⠁⣼⠀⠀⠉⠉⣽⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⡄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⣷⣤⡉⠓⠦⠼⣧⡀⠀⠀⠀⣰⡇⢠⠋⠀⠀⠀⠙⠶⣯⣀⠀⠀⠀⣿⠀⠀⠀⠀⡴⠚⠛⠳⣆⠀⠀⠀⠀⠸⣇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣶⣶⣦⣽⣶⣶⣾⣉⣉⠙⣄⠀⠀⠀⠀⠀⠈⠙⠛⠛⠛⠻⡆⠀⠀⠀⠀⠀⠀⠀⢹⡆⠀⠀⠀⠀⣿
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⢦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣄⠀⠀⠀⠀⠀⢀⡾⠀⠀⠀⠀⢰⡇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠛⠛⠿⠿⠿⠿⠛⠛⠉⠁⠀⠀⠀⠙⢷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠉⠳⠶⢤⡤⠴⠛⠁⠀⠀⠀⢠⡿⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠻⢶⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⠟⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⠶⣦⣤⣤⣀⣀⣀⣀⣠⣤⡴⠾⠋⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  WILD: CATERPIE (Bug) — Viridian Forest
    # ----------------------------------------------------------
    "caterpie": {
        "name": "Caterpie",
        "type": "bug",
        "max_hp": 45,
        "hp": 45,
        "xp": 0,
        "level": 1,
        "moveset": {
            "tackle":     {"damage": 5, "type": "normal"},
            "string shot": {"damage": 10, "type": "bug"}
        },
        "desc": "A Worm Pokemon. It releases a stench from its antenna to repel enemies. It grows by molting.",
        "art": """
               Pokemon: Caterpie
              Type: Bug  |  #010
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡠⠤⠀⠀⠒⠒⣂⣤⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢀⠔⠋⠓⠤⡀⠀⠀⢀⡠⠚⠉⠀⠀⠀⢀⡤⣖⢯⡳⠀⠈⡇⠉⠓⢤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢸⠀⠀⠀⠀⠈⠑⠶⣁⠀⠀⢀⣠⠴⠊⠷⠛⠈⠁⠀⠀⣀⠇⣀⣀⣀⡈⠢⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠙⠢⠤⣀⣀⠀⠀⠈⠉⠉⠁⠀⠀⢀⣀⡠⠤⠔⠒⠋⡱⠋⣠⡤⠤⢬⡓⣌⢦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⡘⠀⠉⠓⢦⠀⠀⠀⡔⠊⠁⠀⠀⠀⠀⠀⢰⠁⣸⣿⡄⠀⠀⠙⡎⢯⢇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢀⠃⠀⠀⠀⠘⡄⠀⣸⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⣿⣿⣿⣷⣶⣶⡇⢸⠘⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⠀⠀⠀⠀⠀⠈⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠈⢆⠘⢿⣿⣿⣿⣿⠇⡜⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠘⡆⠀⢠⠔⠂⠉⠉⠉⠉⠉⠐⠢⣀⠀⠀⠀⠀⠈⠳⢄⡙⠛⠛⣩⠞⠀⢀⡋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠱⣰⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⡄⠀⠀⠀⠀⠀⠈⠉⠉⠀⠀⠀⣸⠙⢆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⡇⠀⡠⠚⠉⠉⠉⠉⠲⢄⠀⠀⠀⠘⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⠃⠀⠎⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠰⣸⠁⠀⠀⠀⠀⠀⠀⠀⢳⠀⠀⢠⣿⣦⣄⠀⠀⠀⠀⠀⣠⠔⠁⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠹⣄⠀⠀⠀⠀⠀⠀⠀⢸⢀⣴⣿⣿⣿⡿⠉⠓⠒⠚⠉⠁⠀⢀⣀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠈⠓⣦⠤⣤⣤⠤⠴⠛⠉⠀⠀⠉⠻⡇⠀⠀⠀⠀⠀⢀⢚⠕⠒⢌⡄⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⢃⠃⠀⠀⡸⠇⡌⠀⠀⠀⠀⠀⠀⠀⢠⠎⠀⠙⡄
⠀⠀⠀⠀⠀⠀⠀⠀⡎⠉⠳⣄⠀⠀⠀⠀⠀⠀⢠⠖⠋⠓⢦⡀⠀⠀⠀⢎⢄⣀⣴⠏⡜⠀⠀⠀⠀⠀⠀⠀⢀⠃⠀⠀⠀⡇
⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⢸⠀⠀⠀⠀⠀⢠⠃⠀⠀⠀⠀⣧⡀⠀⠀⠀⠉⠉⡠⠞⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⢠⠃
⠀⠀⠀⠀⠀⠀⠀⠀⠘⠦⠤⢞⠀⠀⠀⠀⠀⠈⢇⡀⠀⠀⣠⠃⠉⠓⠒⠒⠒⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠎⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡎⠉⠒⠒⠶⠒⠒⠊⠉⠉⠉⠀⢳⠀⠀⠚⠸⣆⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⡀⠀⡜⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣇⠀⠀⠀⠀⠀⠀⠀⢀⠤⠐⠤⣼⠀⠀⠲⠞⡽⠉⢆⡀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠳⡞⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣏⠳⣄⠀⠀⠀⠀⠀⡇⠀⠀⠀⢘⠄⢀⡠⠞⢀⡶⠶⣝⠢⡤⣀⣀⣀⣀⡠⣖⢉⠳⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠒⠤⠝⠲⡦⠤⠤⠧⣀⣀⡤⠞⠉⢣⡀⠀⠀⠳⣤⡶⠀⡃⢀⡴⠦⡌⢢⠓⢊⠇⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠢⣀⠀⠀⠀⠀⠀⠀⠀⣹⠦⢄⡀⠀⠀⠀⡇⠀⠙⠚⠁⣸⡴⠃⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠑⠶⣤⡤⠤⠖⠊⠁⠀⠀⠈⠉⢑⠞⠒⠒⠒⣉⠽⠋⠁⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠒⠒⠤⠤⠤⠴⠾⠥⠤⠒⠒⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  WILD: GENGAR (Ghost/Poison)
    # ----------------------------------------------------------
    "gengar": {
        "name": "Gengar",
        "type": "ghost/poison",
        "max_hp": 60,
        "hp": 60,
        "xp": 0,
        "level": 1,
        "moveset": {
            "shadow ball":  {"damage": 14, "type": "ghost"},
            "sludge bomb":  {"damage": 12, "type": "poison"}
        },
        "desc": "A Shadow Pokemon. It hides in the shadows of rooms, waiting to steal the life force of those who enter.",
        "art": """
               Pokemon: Gengar
              Type: Ghost/Poison  |  #094

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠢⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡄⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣷⡀⠀⠀⠑⢄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣧⠀⠀⠀⠀⠑⢄⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡠⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⣇⠀⠀⠀⠀⠀⠑⢄⣰⠉⠢⣀⠐⡀⢀⣀⠤⠐⠂⠉⠀⡼⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢠⣀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣆⠀⠀⠀⠀⠀⠀⠙⠀⠀⠈⠀⠈⠁⠀⠀⠀⠀⠀⣼⠁⠀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢴⣶⣾⣿⡟⠲⢤⣀⠀⠀⠀⣿⣿⣿⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢨⣟⣁⣀⣀⣀⣀⣀⣀⣀⣀⡀⠀⠀⠀⠀⠀⢀⠀
⠀⣨⣿⣿⣷⣄⠀⠈⠑⠢⠄⠛⠛⠿⠧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣤⠞⠁
⠈⠉⠻⣿⣿⣿⣷⣄⠀⣤⣤⣤⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣶⣿⡷⠂⠀⠀⠀⠀⢀⣀⣤⣶⣿⡿⠟⠁⠀⠀
⠀⠀⠀⠈⢿⣿⣿⣿⣧⣿⣿⣿⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣿⣿⣿⣿⠞⠁⣀⣤⣴⣾⣿⣿⣿⡿⠋⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⠆⢃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣴⣿⣿⣿⣿⣿⣿⣷⣾⣿⣿⣿⣿⣿⣿⠟⠉⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⣿⣿⣿⡏⠀⠀⢆⠀⠀⢀⠀⠀⠀⠀⠀⠀⣨⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⢈⣶⣶⣾⣿⣦⣤⠄⠀⠀⢠⣿⣿⣿⡿⠟⢻⣿⣿⣿⣿⣿⣿⣿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⣿⡿⣿⣿⣷⣄⠀⠀⠘⣿⣿⣿⣿⣿⣿⣁⣴⣿⡿⠟⠉⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⠒⠒⠒⠤⠤⠤⠀⢀⣀⡀⠀⠀⠀
⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⡇⠈⢻⣿⣿⣿⣶⣶⣿⣿⣿⣿⣿⣿⡿⠛⠙⠃⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠷⣀⠀⠀
⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⡇⠀⡸⠉⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣤⣄⣀⣀⣠⣴⣿⣿⣿⣿⣿⣿⣿⣥⣤⣀⠀⠀⠀⠀⠀⠀⠀⣀⡌⠁⠀⠀
⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣷⡀⡇⠀⠀⠀⡸⠙⠻⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣟⠋⠁⠀⣀⣠⡤⠖⠚⠉⠉⠁⠀⠀⠀
⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀⢀⠃⠀⠀⠀⠀⠀⢩⠉⠉⠉⠉⢻⠉⠉⣩⣿⣿⣿⣿⣿⣿⣿⣿⡷⠾⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣜⡀⠀⠀⠀⠀⠀⡘⠀⠀⠀⠀⣼⣠⣾⣿⣿⣿⣿⣿⣿⣿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣦⣤⣤⣇⣀⣀⣤⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⣿⣿⠉⠙⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠃⠀⠀⠀⠀⠀⠉⠻⣿⣿⣿⣿⠿⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⠏⠀⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢿⣿⣿⣿⣿⣿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⠿⠟⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  WILD: PIDGEY (Normal/Flying) — Viridian Forest
    # ----------------------------------------------------------
    "pidgey": {
        "name": "Pidgey",
        "type": "normal/flying",
        "max_hp": 40,
        "hp": 40,
        "xp": 0,
        "level": 1,
        "moveset": {
            "tackle": {"damage": 7, "type": "normal"},
            "gust":   {"damage": 12, "type": "flying"}
        },
        "desc": "A Tiny Bird Pokemon. Very common in forests and woods. It flaps its wings to kick up dust for defense.",
        "art": """
               Pokemon: Pidgey
              Type: Normal/Flying  |  #016

⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⢴⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣀⡴⣧⠔⠋⠀⠞⣛⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⡰⢙⡔⠁⢀⣠⡴⠾⠛⠓⣶⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⢀⣠⣷⣾⣶⣿⣭⡤⢤⣤⣤⣤⣄⣈⣓⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣾⣡⣀⡀⠸⡏⠙⠻⣤⣾⣿⣿⣶⡢⢿⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠉⢻⣽⡷⣿⠀⠀⠀⠙⣿⣿⣿⡗⡺⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⣾⣥⣞⡟⠀⠀⠀⢠⣿⠟⡣⡍⠵⣻⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢀⠏⠁⠀⠀⠀⢀⠏⠀⣘⣱⡼⠛⠓⠛⠦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⡘⠀⠀⠀⠀⠀⠘⣆⠠⣟⡟⠀⠀⠀⠀⠀⠀⠉⢲⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⡰⠁⠀⠀⠀⠀⠀⠀⠈⠳⣾⠁⠀⠀⠀⠀⠀⠀⠀⠈⡳⢿⣧⠀⠀⠀⠀⣀⠴⠢⠤⣄⡀⠀⠀
⢠⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⡄⠀⠀⠀⠀⠀⠀⠀⡀⢗⣺⣿⠀⢀⣠⠔⠉⠀⠀⠀⠉⠓⠤⣀
⢸⢠⠀⠀⡄⠀⠀⢀⠀⢣⡀⣿⣏⢟⣛⠶⣛⠷⣄⣦⡝⡾⣜⣿⢿⡿⣏⣶⣶⡶⠶⢛⠩⢛⣾⡏
⢹⣸⠀⠀⢧⡀⠀⠘⡄⠀⣧⡆⢿⡞⣧⣻⢼⡻⣿⣶⣿⣽⡟⠋⢈⣷⡿⣏⣶⣹⣭⣦⣇⡦⠶⠛
⠀⠙⢇⣰⣸⣷⡀⠀⢳⣀⡟⠁⠈⢿⣳⣝⢾⣱⢿⣎⠁⠉⠀⠀⡈⡟⡍⠉⠉⠁⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠈⠫⣉⠙⠒⠚⠉⠀⠀⠀⠀⠙⠿⣟⡿⠞⠋⠀⡀⠀⠀⠑⡸⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠑⠢⣀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠲⢤⣀⠈⠢⣄⠀⠘⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣀⣀⣀⣀⣨⠷⢲⣶⣤⣤⡤⠶⡶⠒⠉⠁⠉⠁⠚⠓⠤⠼⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢠⠚⣻⣭⠻⣟⣹⡭⠶⢧⢮⠿⣻⠅⠀⠛⠶⠦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠙⠋⠉⠧⠶⡟⢁⡷⢤⠾⢏⠉⢁⡴⠛⠙⠒⠒⠓⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠋⠁⠀⣇⠴⠾⢿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  WILD: EEVEE (Normal)
    # ----------------------------------------------------------
    "eevee": {
        "name": "Eevee",
        "type": "normal",
        "max_hp": 55,
        "hp": 55,
        "xp": 0,
        "level": 1,
        "moveset": {
            "tackle":      {"damage": 8, "type": "normal"},
            "swift":       {"damage": 13, "type": "normal"}
        },
        "desc": "An Evolution Pokemon. Its genetic code is irregular. It may mutate if exposed to radiation from element stones.",
        "art": """
               Pokemon: Eevee
              Type: Normal  |  #133

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣤⠤⢤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⡤⠴⠚⠋⣉⣠⣤⠆⠲⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠰⠋⠁⣠⣴⣾⣿⣿⡿⠃⣨⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡴⠉⠀⣤⡴⣟⣿⣳⣿⣾⡿⠁⣰⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣧⠈⣉⠉⠁⠒⠂⠠⠄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⠋⠀⣤⣛⢧⣻⣽⡿⣯⣷⡿⠁⣰⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠘⢧⠀⠄⠈⠀⠒⠠⠄⡀⠈⠑⠢⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⠤⣀⠀⠀⠀⠀⠀⣰⠃⠀⣾⣵⣾⣿⣿⣿⣿⣿⡟⢁⡴⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠈⢳⡀⠢⠀⠀⠀⢄⠀⠉⠰⣤⣀⠹⢤⣄⠀⠀⠀⣀⠀⢺⡅⠀⠐⠚⠒⠾⡄⠈⢳⣶⢦⣄⣰⠇⢀⣾⣿⣿⣿⣿⣿⣿⣿⠟⣠⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡟⢦⠀⠀
⠀⠀⠀⠱⣄⠑⣄⢀⠠⣑⢮⣳⣼⣿⣷⣆⡈⢣⡀⢘⡏⠉⠘⠛⢦⠀⠀⠀⠀⠀⠀⠀⠁⠈⢻⠏⢀⣾⣿⣿⣿⣿⣿⣿⠟⣣⣞⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡟⠘⠈⣥⠀
⠀⠀⠀⠀⠈⠳⣌⠻⢷⣿⣾⣿⣿⣿⣿⣿⣿⡄⣞⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠚⠁⠘⠋⣼⣿⣿⠿⢋⣱⡼⠙⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⠎⠀⠀⠀⢸⠄
⠀⠀⠀⠀⠀⠀⠈⠳⢦⣉⠛⠿⢿⣿⣿⣿⣿⣟⡲⡕⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣰⣶⣩⡶⠾⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⡤⠴⠒⠋⠀⠀⠀⠁⠀⠀⡆
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠳⠶⢤⣬⣉⣛⠻⣓⠅⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⡍⢻⡆⠀⠀⠀⠀⠀⠀⠀⣠⠤⠖⠛⣈⠉⡐⢂⡜⡁⠀⠀⠀⠀⠀⠀⠀⢱
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⡻⠀⠈⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠴⢂⣤⡀⠀⠀⠘⢸⡇⠀⠀⠀⠀⢀⡴⠋⢅⠢⠑⡨⠀⠀⡑⢢⣊⡀⠄⡖⠀⠀⠀⠀⠀⢸
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⠀⠀⣤⠞⠇⠀⠀⠀⠀⠀⠀⠀⢠⣿⡏⢀⣆⠀⠀⠀⡏⠀⠀⢀⡴⢫⠔⡉⢄⠢⠑⡄⢃⠔⡠⢉⠡⡐⠌⣂⠠⡀⠀⠀⠀⢸
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⠀⢰⣿⣤⣾⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣾⣧⠀⠀⠀⡇⠀⢀⡾⣙⢆⡣⢌⠰⢈⠡⡐⠌⡰⢀⠣⡐⠄⡃⢄⠂⠥⢀⠠⣚⡘
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡆⢸⣿⣿⣿⠀⠀⢀⣶⠀⠀⠀⠀⢿⢿⣿⡇⠀⢀⣰⡏⠴⣸⡏⡸⡎⡶⢁⠆⡁⢆⠁⡎⠠⡈⢠⠀⢇⡈⢠⠈⡄⢁⠴⢁⡇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣧⠈⠶⠿⠟⠀⠀⠀⠁⠀⠀⠀⡀⠈⠉⠉⠀⡄⠎⡼⠀⠀⠉⠻⣵⢣⡝⣣⠎⡰⠈⡔⠠⢃⠜⡠⢉⠤⡘⠄⢣⠘⠤⣉⠆⡇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣏⠀⠀⠀⠀⠀⠓⠒⠉⠃⠒⠋⠁⢀⢠⠒⣍⠸⣸⠃⠐⠂⠤⢀⢹⣣⢞⡱⣎⠥⣃⠔⡡⢊⠤⠑⡌⠰⢠⠉⢆⡘⢒⠤⢺⠄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢷⣄⡀⡀⣀⢀⡀⣀⠠⢄⡐⠦⡑⣊⢱⡤⠟⠁⠀⠀⠀⠀⠀⠙⢶⢫⢶⣍⡞⣜⢢⡕⢢⢌⡑⣨⢑⢢⡉⢦⡘⣅⢪⡟⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡼⡁⠉⠒⡶⢬⣰⣁⣞⣠⣃⠶⠵⠚⠉⢣⠀⠀⠀⠀⠀⠀⠀⡀⢀⢣⢊⠹⢾⣥⡳⢞⡱⣎⡳⣥⢋⡦⣙⢦⡱⣬⠟⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠖⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢣⠀⠀⠀⠀⠀⠀⢡⢸⢸⢠⠃⠎⢷⡻⣭⠷⣭⢳⣎⠷⡜⢵⣪⠞⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣐⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡌⡜⢢⠉⡜⠸⣿⣾⣽⣎⡷⣮⠟⠞⠉⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣉⠀⠀⠀⠀⡌⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡞⠟⡘⢄⠣⢌⡑⣾⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⡄⠀⠀⠀⢃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⢀⣎⣠⢔⢣⣼⠎⡜⣠⠋⡴⣈⠽⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠢⣀⠀⠀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⠴⢋⠔⣠⢪⠿⣆⢣⠒⡤⢓⠴⣡⠖⠹⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠒⠀⠷⢄⠀⠀⠀⠀⠀⠀⠀⠀⠀⡼⠋⠀⠁⠳⡌⣴⡏⠀⠉⠳⣭⣒⣭⠶⠏⡌⠡⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢶⣤⠀⢀⠀⠀⠀⢠⠁⠀⠀⠀⠀⢰⡿⠁⠀⠀⠀⠀⢸⡏⣴⠡⣮⢁⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⢷⣾⡀⢰⣶⠆⠀⠀⠀⠀⠀⣘⠃⠀⠀⠀⠀⠀⠈⠳⣧⣘⣳⡼⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣍⡞⣻⣟⡼⠁⠄⣀⠀⠀⢠⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠓⠿⣷⠋⡝⠀⣂⡁⠛⣠⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣞⣀⣸⠅⣈⣴⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  WILD: MIMIKYU (Ghost/Fairy)
    # ----------------------------------------------------------
    "mimikyu": {
        "name": "Mimikyu",
        "type": "ghost/fairy",
        "max_hp": 55,
        "hp": 55,
        "xp": 0,
        "level": 1,
        "moveset": {
            "shadow claw":  {"damage": 12, "type": "ghost"},
            "play rough":   {"damage": 14, "type": "fairy"}
        },
        "desc": "A Disguise Pokemon. It wears a ragged Pikachu costume to look less scary, as its true form is said to cause illness.",
        "art": """
               Pokemon: Mimikyu
              Type: Ghost/Fairy  |  #778

⠀⠀⠀⠀⠀⢀⣤⣶⡖⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣴⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⣸⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⣠⣾⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣶⣶⣦⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⣿⣿⣿⣿⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⣽⣿⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⣿⣿⣿⣿⣿⣿⠿⠿⠿⠿⠿⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢰⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⣿⣿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢸⣿⣿⣿⣿⣿⣿⣷⡀⣀⣤⣶⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠁⠀⠀⠈⢿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠹⣿⣿⣿⡟⠉⠉⠙⢿⣿⣿⣿⣿⣿⠀⠀⠀⠀⢸⣿⣿⣿⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢿⣿⣿⡀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣷⣄⣀⣠⣿⡿⠉⠙⢿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⣿⠿⣧⡀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠁⠀⠀⠘⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⠁⠀⠈⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠿⠿⠋⡀⠀⠀⢰⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢸⡀⠀⢀⣄⡈⠙⠻⠟⢁⣠⣈⠙⢁⣠⣶⣤⣾⣿⣦⣴⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠈⢷⣤⣾⣿⣿⣷⣤⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣤⣶⣿⣿⣷⠀
⠀⠀⠀⠀⠀⠙⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⣀⣤⣾⣿⣿⣿⣿⣿⣿⣿⡇
⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠙⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡄⠀⠀⠀⣿⣿⣿⣿⣿⣿⠿⠟⠛⠛⠉⠉⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⠿⣿⣿⡿⢿⣿⣿⣿⣿⣿⣿⣧⠀⢀⣴⣿⣿⣿⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⣿⣿⣿⣿⠀⣿⣿⡇⠈⣿⣿⣿⣿⣿⣿⣿⡀⢾⣿⣿⠿⠟⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⣿⣿⣿⣿⣤⣿⣿⣷⣼⣿⣿⣿⣿⣿⣿⣿⡇⢨⣿⣿⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢀⣀⣤⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠾⠿⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠻⠿⠿⠯⠉⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠉⠉⠀⠀⠈⠉⠀⠀⠙⠋⠁⠈⠛⠋⠈⠛⠿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  WILD: ZUBAT (Poison/Flying) — Mt. Moon Cave
    # ----------------------------------------------------------
    "zubat": {
        "name": "Zubat",
        "type": "poison/flying",
        "max_hp": 40,
        "hp": 40,
        "xp": 0,
        "level": 1,
        "moveset": {
            "bite":       {"damage": 10, "type": "normal"},
            "wing attack": {"damage": 12, "type": "flying"}
        },
        "desc": "A Bat Pokemon. It has no eyes. It uses ultrasonic waves to detect obstacles and navigate in dark caves.",
        "art": """
               Pokemon: Zubat
              Type: Poison/Flying  |  #041

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡄⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⠻⣷⣦⡀⠀⠀⠀⠀⠀⠀⠀⣾⣿⡄⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⡀⠀⠀⠀⢸⡇⠀⠘⢿⣿⣷⡄⠀⠀⠀⠀⢸⣿⡿⠛⡀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣴⣾⣿⣿⣿⡆⠀⠀⢸⡇⠀⠀⠈⢻⣿⣿⣦⠀⠀⠀⣼⣿⠀⠀⡇⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣿⣿⣿⣿⣿⣿⣿⣿⡄⠀⢸⡇⢀⣤⣤⣀⢻⣿⣿⣧⠀⠀⣿⣿⡀⠤⡇⠀⢠⣴⣄⠀⠀
⠀⠀⠀⠀⠀⠀⢠⣾⣿⡿⠋⠉⠀⠀⠀⠉⠻⣿⣿⡄⠀⡇⡼⠁⠀⠀⢙⣿⣿⣿⣷⣤⣿⣿⠀⠀⣇⣰⣿⣿⣿⡄⠀
⠀⠀⠀⠀⠀⣴⣿⣿⠏⠀⠀⠀⠀⠀⠀⠀⢠⣾⣿⣿⣄⠸⡇⠀⠀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣦⠀⣿⣿⣿⣿⣿⣧⠀
⠀⠀⠀⢀⣾⣿⣿⠃⠀⠀⠀⠀⠀⠀⠀⣴⣿⠿⠛⠻⣿⣆⢳⣄⣴⣿⣿⣿⣿⣿⣿⡿⢿⣿⣿⣧⣿⣿⣿⠉⠹⣿⠀
⠀⠀⢀⣾⣿⡿⠁⠀⠀⠀⠀⠀⠀⢠⣾⠟⠁⠀⠀⠀⠘⢿⣎⢿⣿⣿⣿⣿⣿⡏⠘⠃⠘⣱⣿⣿⣿⣿⠇⠀⠀⣿⠀
⠀⠀⣼⣿⡿⠁⠀⠀⠀⠀⠀⠀⣰⡿⠋⠀⠀⠀⠀⠀⠀⣈⣿⣿⣿⣿⣿⣿⣿⠀⡀⠀⢀⢹⣿⣿⣿⡿⠀⠀⠀⣿⡆
⠀⢠⣿⣿⠃⠀⠀⠀⠀⠀⠀⣰⡟⠁⠀⠀⢀⣠⣴⣶⡿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣷⣤⣿⣾⡿⣿⣿⠇⠀⠀⠀⣿⠁
⠀⣼⣿⠇⠀⠀⠀⠀⠀⠀⣴⠏⠀⢀⣠⣶⣿⡿⠛⢉⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠏⠀⣿⣿⠀⠀⠀⠀⣿⠀
⠀⣿⡟⠀⠀⠀⠀⠀⢀⣼⠏⣠⣴⣿⡿⠛⠁⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⠀⢀⣿⡇⠀⠀⠀⢰⣿⠀
⢠⣿⠃⠀⣀⣠⣤⣤⣾⣿⣾⡿⠋⠁⠀⠀⠀⠀⠀⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⢧⡀⣼⣿⠀⠀⠀⠀⣸⡏⠀
⢸⣿⣠⣾⣿⠿⠿⠿⢿⣿⠋⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠀⠀⢻⣿⡏⠀⠀⠀⢀⣿⠇⠀
⢸⡿⠛⠉⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⡿⠋⠛⠿⢿⣿⣿⡿⠋⠁⠀⠀⠀⢸⣿⣷⣦⠀⠀⣼⡟⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⡿⠋⠀⠀⠀⢠⣿⡿⠋⠀⠀⠀⠀⠀⠀⠋⠉⠉⢿⡇⣸⡟⠁⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⡿⠋⠀⠀⠀⠀⣰⣿⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⠟⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⠟⠁⠀⠀⠀⠀⢀⣾⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⠃⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠶⠋⠁⠀⠀⠀⠀⠀⣴⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⣠⠞⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  WILD: PSYDUCK (Water) — Cerulean Lake
    # ----------------------------------------------------------
    "psyduck": {
        "name": "Psyduck",
        "type": "water",
        "max_hp": 50,
        "hp": 50,
        "xp": 0,
        "level": 1,
        "moveset": {
            "water gun":  {"damage": 10, "type": "water"},
            "confusion":  {"damage": 12, "type": "psychic"}
        },
        "desc": "A Duck Pokemon. It always has a headache. It uses mysterious psychic powers when its headache worsens.",
        "art": """
               Pokemon: Psyduck
              Type: Water  |  #054
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⠀⠀⠀⠀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣿⣿⣷⡀⠀⠀⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣄⠀⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⣿⣆⢸⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣶⣤⣙⣿⣿⣾⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⠻⣿⣿⡿⠿⠿⠿⠿⠗⠶⠶⠶⠤⢤⣄⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡴⠖⠋⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠓⠦⣤⣤⢤⡞⢦⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⢦⡀⠈⢧⡀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢀⣄⢀⣴⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣦⠀⠱⣄⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣾⠈⠉⠀⠻⡷⠀⠀⣠⠖⠚⠉⠉⠉⠉⠓⢦⡀⠀⠀⠀⠀⠀⡤⠚⠉⠉⠉⠉⠑⠢⣄⠀⠈⢧⠀⠈⢳⡀⠀⠀
⠀⠀⠀⠀⠀⢰⠇⠀⠀⠀⠀⡇⢠⡞⠀⠀⠀⠀⢀⡀⠀⠀⠀⢹⠀⠀⠀⠀⢸⠁⠀⠀⡤⠀⠀⠀⠀⠈⣇⠀⠸⡆⠀⠀⢻⡄⠀
⠀⠀⠀⠀⢠⡏⠀⠀⠀⠀⠀⡇⠸⡇⠀⠀⠀⠀⠀⠀⠀⠀⢀⡞⠀⠀⠀⠀⠈⠣⣀⠀⠀⠀⠀⠀⠀⣠⠇⠀⠀⡇⠀⠀⠀⢿⠀
⠀⠀⠀⢀⡞⠀⠀⠀⠀⠀⠀⡇⠀⠙⠲⢤⣀⣀⣀⣀⠤⠖⠋⠀⣀⡴⠚⠓⠢⣄⡈⠙⠒⠒⠒⠒⠋⠁⠀⠀⢸⠃⠀⠀⠀⢸⡆
⠀⠀⠀⣼⠁⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⠴⠚⢥⡀⠀⠀⠀⡀⠙⠓⠒⠶⠦⢤⡄⠀⠀⣠⡏⠀⠀⠀⠀⢸⡇
⠀⠀⢰⡇⠀⠀⠀⠀⠀⠀⠀⢻⠀⠀⢀⣤⠶⠒⠚⠋⠉⠁⠀⠀⠀⠁⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⣇⢀⡴⠋⠀⠀⠀⠀⠀⣸⠃
⠀⠀⢸⠃⠀⠀⠀⠀⠀⠀⠀⢸⣧⡀⠀⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠻⣄⠀⠀⠀⠀⠀⢀⡟⠀
⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠘⡏⠉⠳⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⡄⠀⠀⢀⡾⠁⠀
⠀⠀⢸⡀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⡀⣠⠞⠀⠀⠀
⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⢠⡇⠀⠸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡿⢻⡏⠀⠀⠀⠀
⠀⠀⠀⢻⡀⠀⠀⠀⠀⠀⢀⡾⠁⠀⠀⠹⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⠟⠁⠀⢷⠀⠀⠀⠀
⠀⠀⠀⠀⠙⠦⣤⣄⣀⠀⠘⠁⠀⠀⠀⠀⠀⠙⠲⠦⣤⣄⣀⣀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣀⣤⠴⠚⠉⠀⠀⠀⠀⠈⣇⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠉⠉⠉⠉⠉⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⡀⠀⠀
⣠⣀⣀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀
⢳⡀⠈⠙⠲⢤⣼⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠇⠀⠀
⠀⠙⢦⡀⠀⠀⠘⣷⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡿⠀⠀⠀
⠀⠀⠀⠙⠶⣄⡀⠈⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡾⠁⠀⠀⠀
⠀⠀⠀⠀⠀⠈⠙⠲⢤⣹⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡴⠋⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⣳⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⢾⡋⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡴⠊⠁⠀⠈⠙⠲⠦⣤⣄⣀⣀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⣤⠴⠖⠛⠉⠀⠀⠉⠳⣄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⡔⠁⠀⠀⢀⠀⠀⠀⠀⢀⠀⠀⠈⢻⠉⠉⠉⠉⠉⠉⢹⠉⠉⠀⠀⡀⠀⠀⠀⠀⢠⡀⠀⠈⢧⡀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠟⠒⠒⠒⠛⠙⣄⠀⣀⡴⠛⠳⢤⣀⡀⣧⠀⠀⠀⠀⠀⢸⡀⣀⣠⠴⠛⠦⣄⠀⢀⡏⠉⠙⠒⠶⠇⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⠁⠀⠀⠀⠀⠀⠉⠉⠀⠀⠀⠀⠀⠈⠉⠁⠀⠀⠀⠀⠈⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

    # ----------------------------------------------------------
    #  WILD: MAGIKARP (Water) — Cerulean Lake
    # ----------------------------------------------------------
    "magikarp": {
        "name": "Magikarp",
        "type": "water",
        "max_hp": 20,
        "hp": 20,
        "xp": 0,
        "level": 1,
        "moveset": {
            "splash": {"damage": 0, "type": "normal"},
            "tackle": {"damage": 5, "type": "normal"}
        },
        "desc": "A Fish Pokemon. Famous for being weak. It can only splash around, making it easy to catch.",
        "art": """
               Pokemon: Magikarp
              Type: Water  |  #129

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣶⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⠟⠁⢻⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⠟⠁⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⡿⣦⣄⠀⣠⡾⠟⠁⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣇⠈⠛⢿⣟⠁⠀⠀⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⠀⠀⠀⠙⠷⠄⠀⠀⠀⠀⠀⠘⣿⢶⣶⣦⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠃⠀⠀⢈⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣾⡟⠛⢿⣷⣦⣤⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣶⠿⠟⠛⠉⠉⠀⠀⠈⣇⠈⠉⠛⢿⠿⣶⣤⡀⠀⠀⠀⢀⣾⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢀⣴⡾⠟⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣄⣀⣠⠞⠀⠀⠙⠻⣷⣤⣴⠿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢀⣴⡿⠋⠀⠀⢀⣠⠤⠤⠤⣄⠀⠀⠀⠀⠀⢇⠀⠈⠳⣄⠀⠀⠀⠈⠙⢿⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⡶⠶⣿⣿⡿⣿⠟
⠀⣀⣴⣿⠋⠀⠀⠀⢰⠏⠀⠀⠀⠀⠈⢳⡀⠀⠀⠀⢸⠀⠀⢀⠎⠀⠀⠀⠀⠀⠈⡿⣷⡄⠀⠀⠀⠀⣀⣴⠟⢋⣡⡶⠛⠉⠀⢰⡏⠀
⢸⣟⠙⢧⡀⠀⠀⠀⣟⠀⠀⠀⠃⠀⠀⢰⠇⠀⠀⠀⠀⡗⠒⠣⡀⠀⠀⠀⠀⠀⠀⢱⠈⢿⣆⠀⢀⡼⠋⢀⡴⠟⠁⠀⠀⠀⠀⡿⠀⠀
⠀⠻⣦⡄⠘⡆⠀⠀⠻⣦⡀⠀⠀⣀⡴⠋⠀⠀⢀⣠⡴⠿⠶⠶⠿⢦⣤⣤⣤⣤⣀⣸⣄⠀⣻⣦⠟⠀⣴⣏⠤⠄⠒⠒⠒⠒⣾⠃⠀⠀
⠀⠀⢿⠺⠀⢱⠀⠀⠀⠈⠛⠛⠛⠉⠀⣀⡴⠞⠋⢁⠴⠒⠒⠊⣉⡉⠓⠒⠒⠒⣶⣿⡿⠛⠉⣿⢀⡾⠋⠀⠀⠀⠀⠀⠀⣰⠏⠀⠀⠀
⠀⠀⢸⣀⡇⢸⠀⠀⠀⠀⣠⣤⣀⠀⢸⠋⠀⢀⣴⠥⠒⠊⠉⠁⠀⠀⠀⢀⣴⠟⠉⢠⠃⠀⠀⠈⣾⠁⠀⠀⠀⠀⠀⠀⣴⠃⠀⠀⠀⠀
⠀⣠⣾⣫⠃⡜⠀⠀⠀⠀⠈⠳⣌⢳⡀⠀⢰⣟⠓⠢⠄⡀⠀⠀⠀⢀⣴⠟⠁⠀⠀⡸⠀⠀⠀⣸⡇⠀⠀⠀⠀⠀⠀⣸⠃⠀⠀⠀⠀⠀
⢰⢧⡟⠁⢠⣇⡀⠀⠀⠀⠀⠀⠸⡄⢷⠀⠀⠈⠛⢦⣀⠀⠀⠀⢠⡟⠁⠀⠀⠀⢀⠇⠀⢀⠜⣿⢧⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀⠀⠀
⡞⢸⠛⠒⠿⣷⣬⡓⠢⠤⣀⡀⠀⣇⠸⡆⠀⠀⠀⡾⠛⢷⣄⣰⡟⠀⠀⠀⠀⠀⣞⣠⡴⡟⠀⣿⠈⢆⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀⠀⠀
⢧⠸⡇⠀⠀⠈⠙⠿⣷⣶⣤⣈⡉⣿⠀⡧⠤⣀⣞⠁⠀⣀⠟⠟⠀⠀⠀⣀⣤⣾⠿⠋⠀⣿⠀⣿⠀⠈⠣⡀⠀⠀⢰⡏⠀⠀⠀⠀⠀⠀
⠘⣆⢳⠀⠀⠀⠀⠀⠀⠈⠙⠛⠿⡇⠀⣷⣶⣿⣤⣭⣭⣤⣴⣶⣶⡾⠿⠛⠉⠁⠀⠀⠀⠸⣇⢸⡇⠀⠀⠈⠢⣀⡾⠁⠀⠀⠀⠀⠀⠀
⠀⠹⣦⢧⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⢸⡿⠃⠀⠀⠀⠀⠀⠀⠀⢻⣦⠀⠀⠀⠀⠀⠀⠀⠀⠹⣦⢿⡄⠀⠀⣴⠟⠁⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠘⣇⢧⠀⠀⠀⠀⠀⠀⠀⢰⠃⢸⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣦⠀⠀⠀⠀⠀⠀⠀⠀⠈⢷⣿⣦⣸⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠸⡎⢧⠀⠀⠀⠀⠀⢀⣾⡄⢸⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⢹⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠻⢿⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢱⠸⡆⠀⠀⠀⠀⠘⠻⡇⢸⣤⡶⠟⢿⣤⡀⠀⣾⠿⣶⣤⣀⣻⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠈⣤⡇⠀⠀⠀⠀⠀⠀⢻⡘⣇⠀⠀⠀⠙⠻⣶⡟⠀⠀⠉⠙⠛⠟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⠀⠈⢧⡙⢦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢰⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠑⢦⣽⣦⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    """
    },

}

# ----------------------------------------------------------
# LEVEL-UP THRESHOLDS
# ----------------------------------------------------------
# A list of tuples: (level, xp_needed_to_reach_that_level)
# When a Pokemon's XP reaches the threshold, it levels up.
# Max level is 5 to keep things simple.
# ----------------------------------------------------------
level_thresholds = [
    (2, 30),
    (3, 80),
    (4, 150),
    (5, 250)
]

# ============================================================
#                    TYPE EFFECTIVENESS CHART
# ============================================================
# Expanded to cover all types in the game (including rock,
# ground, psychic for the new Pokemon).
# Usage: type_chart[attack_type][defender_type] = multiplier
#   2.0 = super effective, 0.5 = not very effective
#   0.0 = no effect, missing = normal (1.0)
# ============================================================

type_chart = {
    "fire":     {"grass": 2.0, "water": 0.5, "fire": 0.5, "bug": 2.0, "rock": 0.5},
    "water":    {"fire": 2.0, "grass": 0.5, "water": 0.5, "rock": 2.0, "ground": 2.0},
    "grass":    {"water": 2.0, "fire": 0.5, "grass": 0.5, "rock": 2.0, "ground": 2.0, "poison": 0.5, "flying": 0.5, "bug": 0.5},
    "electric": {"water": 2.0, "flying": 2.0, "grass": 0.5, "electric": 0.5, "ground": 0.0},
    "bug":      {"grass": 2.0, "psychic": 2.0, "fire": 0.5, "flying": 0.5, "poison": 0.5},
    "flying":   {"grass": 2.0, "bug": 2.0, "rock": 0.5, "electric": 0.5},
    "normal":   {"rock": 0.5, "ghost": 0.0},
    "poison":   {"grass": 2.0, "poison": 0.5, "rock": 0.5, "ground": 0.5},
    "rock":     {"fire": 2.0, "flying": 2.0, "bug": 2.0, "water": 0.5, "grass": 0.5, "ground": 0.5},
    "ground":   {"fire": 2.0, "electric": 2.0, "rock": 2.0, "poison": 2.0, "grass": 0.5, "flying": 0.0, "bug": 0.5},
    "psychic":  {"poison": 2.0, "psychic": 0.5},
    "ghost":    {"ghost": 2.0, "psychic": 2.0, "normal": 0.0},
    "fairy":    {"dragon": 2.0, "ghost": 0.5, "poison": 0.5, "normal": 2.0},
}

# ============================================================
#                  EXPLORATION AREAS
# ============================================================
# Each area is a dictionary with:
#   name        - display name shown in the area selection menu
#   description - short flavour text shown under the name
#   wild_pokemon - list of pokemon_db keys that can appear here
#   trainer_chance - probability (0.0 to 1.0) of encountering
#                    an NPC trainer instead of a wild Pokemon
#   color       - colorama color used when displaying this area
# ============================================================

area_data = {
    "1": {
        "name": "Viridian Forest",
        "description": "A dense, green forest buzzing with bug-type Pokemon.",
        "wild_pokemon": ["caterpie", "gengar", "pidgey", "eevee"],
        "trainer_chance": 0.20,
        "color": Fore.GREEN
    },
    "2": {
        "name": "Mt. Moon Cave",
        "description": "A dark, rocky cave echoing with the cries of Zubat.",
        "wild_pokemon": ["mimikyu", "zubat", "eevee"],
        "trainer_chance": 0.25,
        "color": Fore.YELLOW
    },
    "3": {
        "name": "Cerulean Lake",
        "description": "A peaceful lake shimmering with water-type Pokemon.",
        "wild_pokemon": ["psyduck", "magikarp", "pidgey"],
        "trainer_chance": 0.20,
        "color": Fore.BLUE
    }
}

# ============================================================
#                    NPC TRAINER DATA
# ============================================================
# Each NPC trainer is a dictionary with:
#   name        - trainer's display name
#   title       - trainer class (e.g. "Bug Catcher")
#   area        - which area key ("1", "2", "3") they appear in
#   color       - colorama color for their dialogue
#   intro       - list of dialogue lines said before battle
#   win_line    - what they say when the player wins
#   lose_line   - what they say when the player loses
#   party       - list of pokemon_db keys (their team)
#   reward_xp   - bonus XP given to ALL player Pokemon on win
#
# NPC Pokemon are created fresh from pokemon_db each encounter,
# just like wild Pokemon. Their level/stats can be boosted
# inline when the battle starts.
# ============================================================

npc_trainers = {
    "bug_catcher": {
        "name": "Bug Catcher Rick",
        "title": "Bug Catcher",
        "area": "1",
        "color": Fore.GREEN + Style.BRIGHT,
        "intro": [
            "Hey! You're walking through my turf!",
            "My bugs are gonna make short work of you!",
            "Let's battle!"
        ],
        "win_line": "Aww man... my bugs need more training.",
        "lose_line": "Ha! Told you my bugs are the best!",
        "party": ["caterpie", "gengar"],
        "reward_xp": 40
    },
    "hiker": {
        "name": "Hiker Brock",
        "title": "Hiker",
        "area": "2",
        "color": Fore.YELLOW + Style.BRIGHT,
        "intro": [
            "Hold it right there, trainer!",
            "You think you can handle the rocks of Mt. Moon?",
            "My Mimikyu will put you to the test!"
        ],
        "win_line": "Whoa! You're tougher than you look, kid!",
        "lose_line": "Haha! The mountain always wins!",
        "party": ["mimikyu", "zubat"],
        "reward_xp": 60
    }
}

# ============================================================
#                      POKEDEX
# ============================================================
# Tracks every Pokemon's seen/caught status.
# Starts with all Pokemon set to "unseen".
# Updated to "seen" when a wild Pokemon appears or an NPC
# sends one out, and "caught" when the player catches one
# or picks it as their starter.
# This is just a dictionary — in syllabus.
# ============================================================

pokedex = {}
for _key in pokemon_db:
    pokedex[pokemon_db[_key]["name"]] = "unseen"

# ============================================================
#              PLAYER PARTY & GAME STATE
# ============================================================
# player_party - list of Pokemon dictionaries (the player's team)
# defeated_trainers - list of trainer keys already beaten
#                     (so they don't re-appear every time)
# ============================================================

player_party = []
defeated_trainers = []

# ============================================================
#                      FUNCTIONS
# ============================================================
# Only two functions — kept to the absolute minimum.
# Everything else in the game is written inline using loops,
# conditionals, and dictionaries (all within syllabus).
# ============================================================

# ----------------------------------------------------------
# FUNCTION 1: perform_attack
# ----------------------------------------------------------
# Handles one Pokemon attacking another.
# - Looks up the move in the attacker's moveset
# - Calculates type effectiveness using the global type_chart
# - Applies damage to the defender
# - Prints colored, dramatic output with pauses
# - Returns the damage dealt (used later for XP/battle logic)
#
# Parameters:
#   attacker - dictionary of the attacking Pokemon
#   defender - dictionary of the defending Pokemon
#   attack   - string name of the move being used
#
# Returns:
#   damage (int) dealt, or 0 if the move was invalid
# ----------------------------------------------------------

def perform_attack(attacker, defender, attack):
    # type_chart is a global variable (defined above in 1C)

    # Safety check: make sure the move exists
    if attack not in attacker["moveset"]:
        print(ERROR_COLOR + "  Move error: '" + attack + "' not found!" + RESET)
        return 0

    move_data = attacker["moveset"][attack]
    attack_type = move_data["type"]

    # Get the color for this move's type
    move_color = type_colors.get(attack_type, Fore.WHITE)

    # Determine the defender's type(s) — split on "/" for dual types
    defender_types = defender["type"].split("/")

    # Calculate the type effectiveness multiplier
    # For dual-type defenders, multiply the effectiveness of each type
    multiplier = 1.0
    for dtype in defender_types:
        multiplier *= type_chart.get(attack_type, {}).get(dtype, 1.0)

    # Calculate final damage
    damage = int(move_data["damage"] * multiplier)

    # Apply damage — HP cannot go below 0
    defender["hp"] = max(0, defender["hp"] - damage)

    # Get display names (use nickname if it exists)
    atk_name = attacker.get("nickname", attacker["name"])
    def_name = defender.get("nickname", defender["name"])

    # Get attacker's type color for their name
    atk_primary_type = attacker["type"].split("/")[0]
    atk_color = type_colors.get(atk_primary_type, Fore.WHITE)

    # --- Print the attack with dramatic pauses ---
    time.sleep(0.3)
    print("  " + atk_color + Style.BRIGHT + " > " + atk_name + RESET + " used " + move_color + Style.BRIGHT + attack.title() + RESET + "!", end="")
    time.sleep(0.5)
    print()

    # Print effectiveness message
    if multiplier > 1:
        time.sleep(0.3)
        print(SUPER_EFF + "    >> It's super effective!" + RESET)
    elif 0 < multiplier < 1:
        time.sleep(0.3)
        print(NOT_EFF + "    >> It's not very effective..." + RESET)
    elif multiplier == 0:
        time.sleep(0.3)
        print(Fore.WHITE + "    >> It has no effect..." + RESET)
        return 0

    # Print damage dealt
    time.sleep(0.2)
    if damage > 0:
        print(Fore.RED + "    Dealt " + str(damage) + " damage to " + def_name + "!" + RESET)
    else:
        print(Fore.WHITE + "    No damage dealt to " + def_name + "." + RESET)

    return damage


# ----------------------------------------------------------
# FUNCTION 2: draw_health_bar
# ----------------------------------------------------------
# Draws a colored health bar for a Pokemon.
# - Green when HP > 50%
# - Yellow when HP is 25% to 50%
# - Red when HP < 25%
# Uses block characters: █ for filled, ░ for empty.
#
# Parameters:
#   pokemon - dictionary of the Pokemon to display
#   label   - optional string to show before the name
#             (e.g. "YOUR" or "WILD" for battle clarity)
# ----------------------------------------------------------

def draw_health_bar(pokemon, label=""):
    bar_len = 20

    # Safety: avoid division by zero
    if pokemon["max_hp"] == 0:
        return

    # Calculate how much of the bar should be filled
    filled_len = int(pokemon["hp"] * bar_len / pokemon["max_hp"])

    # Determine bar color based on HP percentage
    hp_percent = pokemon["hp"] / pokemon["max_hp"]
    if hp_percent > 0.5:
        bar_color = Fore.GREEN + Style.BRIGHT
    elif hp_percent > 0.25:
        bar_color = Fore.YELLOW + Style.BRIGHT
    else:
        bar_color = Fore.RED + Style.BRIGHT

    # Build the bar string
    bar = bar_color + "█" * filled_len + Fore.WHITE + "░" * (bar_len - filled_len) + RESET

    # Get display name (nickname if it exists, otherwise species name)
    display_name = pokemon.get("nickname", pokemon["name"])

    # Get type color for the name
    primary_type = pokemon["type"].split("/")[0]
    name_color = type_colors.get(primary_type, Fore.WHITE)

    # Show level if available
    level_str = ""
    if "level" in pokemon:
        level_str = Fore.WHITE + " Lv." + str(pokemon["level"]) + RESET

    # Build the label prefix (e.g., "YOUR " or "WILD ")
    label_str = ""
    if label:
        label_str = Fore.WHITE + label + " " + RESET

    # Print the full health bar line
    print("  " + label_str + name_color + Style.BRIGHT + display_name + RESET + level_str + "  " + bar + "  " + bar_color + str(pokemon["hp"]) + "/" + str(pokemon["max_hp"]) + " HP" + RESET)


# ----------------------------------------------------------
# FUNCTION 3: check_level_up
# ----------------------------------------------------------
# Checks if a Pokemon has enough XP to level up.
# Uses level_thresholds (list of tuples) to determine when
# a Pokemon should gain a level. On level-up:
#   - Level increases
#   - Max HP increases by 5 (current HP also goes up by 5)
#   - Every move's damage increases by 2
# Shows a dramatic LEVEL UP banner with colored output.
#
# Parameters:
#   pokemon - dictionary of the Pokemon to check
#
# Returns:
#   True if the Pokemon leveled up, False otherwise
# ----------------------------------------------------------

def check_level_up(pokemon):
    leveled_up = False
    p_type = pokemon["type"].split("/")[0]
    p_color = type_colors.get(p_type, Fore.WHITE)
    p_display = pokemon.get("nickname", pokemon["name"])

    for threshold in level_thresholds:
        if pokemon.get("level", 1) < threshold[0] and pokemon.get("xp", 0) >= threshold[1]:
            pokemon["level"] = threshold[0]
            pokemon["max_hp"] = pokemon["max_hp"] + 5
            pokemon["hp"] = min(pokemon["hp"] + 5, pokemon["max_hp"])
            for move_key in pokemon["moveset"]:
                pokemon["moveset"][move_key]["damage"] = pokemon["moveset"][move_key]["damage"] + 2

            if not leveled_up:
                print()
                print(TITLE_COLOR + "  ╔═══════════════════════════════════════╗" + RESET)
                print(TITLE_COLOR + "  ║       ★  L E V E L   U P !  ★        ║" + RESET)
                print(TITLE_COLOR + "  ╚═══════════════════════════════════════╝" + RESET)

            print()
            typewrite("  " + p_color + Style.BRIGHT + p_display + RESET + " grew to level " + str(pokemon["level"]) + "!", 0.03)
            print(Fore.WHITE + "  Max HP: " + Fore.GREEN + Style.BRIGHT + str(pokemon["max_hp"]) + RESET + Fore.WHITE + "  |  Moves powered up!" + RESET)
            time.sleep(0.8)
            leveled_up = True

    return leveled_up


# ============================================================
#              MAIN GAME LOOP STARTS HERE
# ============================================================

# ──────────────────────────────────────────────────────────
#  TITLE SCREEN
# ──────────────────────────────────────────────────────────
# Big ASCII art title + typewriter welcome message
# Screen is cleared first for a clean start
# ──────────────────────────────────────────────────────────

clear()

# ASCII art title — stored as a plain string, printed in yellow
title_art = r"""
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║     ____       _                                          ║
    ║    |  _ \ ___ | | _____ _ __ ___   ___  _ __              ║
    ║    | |_) / _ \| |/ / _ \ '_ ` _ \ / _ \| '_ \            ║
    ║    |  __/ (_) |   <  __/ | | | | | (_) | | | |            ║
    ║    |_|   \___/|_|\_\___|_| |_| |_|\___/|_| |_|            ║
    ║                                                           ║
    ║           T E R M I N A L   E D I T I O N                ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
"""

# Print the title in bright yellow
print(TITLE_COLOR + title_art + RESET)

time.sleep(0.5)

# Typewriter welcome messages
typewrite("  Welcome to the world of Pokemon!", 0.04)
time.sleep(0.3)
typewrite("  A world full of mysterious creatures called Pokemon.", 0.03)
time.sleep(0.3)
typewrite("  Some people keep them as pets. Others battle with them.", 0.03)
time.sleep(0.3)
typewrite("  Your adventure is about to begin...", 0.04)
time.sleep(0.8)

print()
print(BORDER_COLOR + "  ─────────────────────────────────────────────────" + RESET)
print()

# ──────────────────────────────────────────────────────────
#  PLAYER NAME INPUT
# ──────────────────────────────────────────────────────────
print(PROMPT_COLOR + "  What is your name, trainer?" + RESET)
player_name = input(PROMPT_COLOR + "  > " + RESET)
if player_name.strip() == "":
    player_name = "Ash"

time.sleep(0.3)
print()
typewrite("  Ah, " + player_name + "! What a fine name!", 0.03)
time.sleep(0.5)
typewrite("  Now it's time to choose your very first Pokemon.", 0.03)
time.sleep(0.5)

# ──────────────────────────────────────────────────────────
#  STARTER SELECTION
# ──────────────────────────────────────────────────────────
# Shows all 4 starters in a bordered menu with type colors.
# After choosing, shows that Pokemon's ASCII art, asks for
# a nickname, and adds it to the player's party.
# Also marks it as "caught" in the Pokedex.
# ──────────────────────────────────────────────────────────

# Map choice numbers to pokemon_db keys
starter_options = {
    "1": "bulbasaur",
    "2": "charmander",
    "3": "squirtle",
    "4": "pikachu"
}

while True:
    print()
    clear()

    # Print bordered starter selection menu
    print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
    print(BORDER_COLOR + "  ║" + TITLE_COLOR + "         CHOOSE YOUR STARTER POKEMON          " + BORDER_COLOR + "║" + RESET)
    print(BORDER_COLOR + "  ╠═══════════════════════════════════════════════╣" + RESET)
    print(BORDER_COLOR + "  ║                                               ║" + RESET)

    # Bulbasaur line
    print(BORDER_COLOR + "  ║  " + MENU_COLOR + "[1] " + type_colors["grass"] + Style.BRIGHT + "Bulbasaur" + RESET
          + Fore.WHITE + "   (Grass/Poison)  HP: 45" + BORDER_COLOR + "       ║" + RESET)

    # Charmander line
    print(BORDER_COLOR + "  ║  " + MENU_COLOR + "[2] " + type_colors["fire"] + Style.BRIGHT + "Charmander" + RESET
          + Fore.WHITE + "  (Fire)         HP: 39" + BORDER_COLOR + "       ║" + RESET)

    # Squirtle line
    print(BORDER_COLOR + "  ║  " + MENU_COLOR + "[3] " + type_colors["water"] + Style.BRIGHT + "Squirtle" + RESET
          + Fore.WHITE + "    (Water)        HP: 44" + BORDER_COLOR + "       ║" + RESET)

    # Pikachu line
    print(BORDER_COLOR + "  ║  " + MENU_COLOR + "[4] " + type_colors["electric"] + Style.BRIGHT + "Pikachu" + RESET
          + Fore.WHITE + "     (Electric)     HP: 35" + BORDER_COLOR + "       ║" + RESET)

    print(BORDER_COLOR + "  ║                                               ║" + RESET)
    print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
    print()

    choice = input(PROMPT_COLOR + "  Enter your choice (1-4): " + RESET)

    # Validate choice
    if choice not in starter_options:
        print(ERROR_COLOR + "  Invalid choice! Please enter 1, 2, 3, or 4." + RESET)
        time.sleep(1)
        continue

    starter_key = starter_options[choice]
    break

# ──────────────────────────────────────────────────────────
#  CREATE STARTER POKEMON INSTANCE
# ──────────────────────────────────────────────────────────
# Deep-copy the template from pokemon_db so the original
# database stays unchanged (important for wild encounters
# that also pull from pokemon_db).
# ──────────────────────────────────────────────────────────

template = pokemon_db[starter_key]

# Copy the moveset (dictionary inside a dictionary)
new_moves = {}
for m_name in template["moveset"]:
    new_moves[m_name] = {
        "damage": template["moveset"][m_name]["damage"],
        "type":   template["moveset"][m_name]["type"]
    }

# Build the new Pokemon dictionary
new_mon = {
    "name":    template["name"],
    "type":    template["type"],
    "max_hp":  template["max_hp"],
    "hp":      template["hp"],
    "xp":      0,
    "level":   1,
    "moveset": new_moves
}

# ──────────────────────────────────────────────────────────
#  SHOW CHOSEN POKEMON + ASCII ART
# ──────────────────────────────────────────────────────────

clear()

starter_type = new_mon["type"].split("/")[0]
starter_color = type_colors.get(starter_type, Fore.WHITE)

print()
print(BORDER_COLOR + "  ═══════════════════════════════════════════════" + RESET)
typewrite("  You chose " + starter_color + Style.BRIGHT + new_mon["name"] + RESET + "!", 0.04)
print(BORDER_COLOR + "  ═══════════════════════════════════════════════" + RESET)

# Print the ASCII art in the Pokemon's type color
art_lines = template["art"].split("\n")
for line in art_lines:
    print(starter_color + line + RESET)

time.sleep(1.0)

# Show the Pokedex description
print(Fore.WHITE + Style.BRIGHT + "  " + template["desc"] + RESET)
print()
time.sleep(0.5)

# ──────────────────────────────────────────────────────────
#  NICKNAME PROMPT
# ──────────────────────────────────────────────────────────
# Ask the player if they want to give their starter a
# nickname. If they type something, it's stored under the
# "nickname" key. If they press Enter, no nickname is set
# and the species name is used everywhere.
# ──────────────────────────────────────────────────────────

print(PROMPT_COLOR + "  Would you like to give " + new_mon["name"] + " a nickname?" + RESET)
print(Fore.WHITE + "  (Press Enter to skip)" + RESET)
nickname_input = input(PROMPT_COLOR + "  > " + RESET).strip()

if nickname_input != "":
    new_mon["nickname"] = nickname_input
    display = nickname_input
    print()
    typewrite("  Great! " + starter_color + Style.BRIGHT + nickname_input + RESET + " is ready for adventure!", 0.03)
else:
    display = new_mon["name"]
    print()
    typewrite("  " + starter_color + Style.BRIGHT + new_mon["name"] + RESET + " is ready for adventure!", 0.03)

# Add the starter to the player's party
player_party.append(new_mon)

# Mark this Pokemon as "caught" in the Pokedex
pokedex[new_mon["name"]] = "caught"

time.sleep(0.8)

print()
print(BORDER_COLOR + "  ─────────────────────────────────────────────────" + RESET)
typewrite("  Your journey begins now, " + player_name + "!", 0.04)
typewrite("  Go explore, catch Pokemon, and become the very best!", 0.03)
print(BORDER_COLOR + "  ─────────────────────────────────────────────────" + RESET)
time.sleep(1.0)

# ──────────────────────────────────────────────────────────
# 2. MAIN ADVENTURE LOOP
# ──────────────────────────────────────────────────────────
# The main game hub. Player picks an action from a bordered
# menu each loop iteration. Screen is cleared each time for
# a clean look.
# ──────────────────────────────────────────────────────────

while True:
    clear()
    print()
    print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
    print(BORDER_COLOR + "  ║" + TITLE_COLOR + "           W H A T   T O   D O ?               " + BORDER_COLOR + "║" + RESET)
    print(BORDER_COLOR + "  ╠═══════════════════════════════════════════════╣" + RESET)
    print(BORDER_COLOR + "  ║                                               ║" + RESET)
    print(BORDER_COLOR + "  ║  " + Fore.GREEN + Style.BRIGHT + "[1]" + Fore.WHITE + "  Explore       " + Fore.WHITE + "(Find Wild Pokemon)  " + BORDER_COLOR + "  ║" + RESET)
    print(BORDER_COLOR + "  ║  " + Fore.CYAN + Style.BRIGHT + "[2]" + Fore.WHITE + "  View Party    " + Fore.WHITE + "(Check your team)    " + BORDER_COLOR + "  ║" + RESET)
    print(BORDER_COLOR + "  ║  " + Fore.MAGENTA + Style.BRIGHT + "[3]" + Fore.WHITE + "  Pokedex       " + Fore.WHITE + "(Pokemon database)   " + BORDER_COLOR + "  ║" + RESET)
    print(BORDER_COLOR + "  ║  " + HEAL_COLOR + "[4]" + Fore.WHITE + "  Pokemon Center " + Fore.WHITE + "(Heal your team)    " + BORDER_COLOR + "  ║" + RESET)
    print(BORDER_COLOR + "  ║  " + Fore.RED + Style.BRIGHT + "[5]" + Fore.WHITE + "  Exit Game     " + Fore.WHITE + "(Save & Quit)       " + BORDER_COLOR + "  ║" + RESET)
    print(BORDER_COLOR + "  ║                                               ║" + RESET)
    print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
    print()

    # Show a quick party summary below the menu
    print(Fore.WHITE + "  " + player_name + "'s Party: " + RESET, end="")
    for p in player_party:
        p_name = p.get("nickname", p["name"])
        p_type = p["type"].split("/")[0]
        p_color = type_colors.get(p_type, Fore.WHITE)
        if p["hp"] == 0:
            print(FAINT_COLOR + p_name + " [FNT]" + RESET + "  ", end="")
        else:
            print(p_color + p_name + RESET + Fore.WHITE + " [" + str(p["hp"]) + "/" + str(p["max_hp"]) + "]" + RESET + "  ", end="")
    print()

    # Show Pokedex + Trainer progress below party
    dex_caught = 0
    dex_seen = 0
    for dk in pokedex:
        if pokedex[dk] == "caught":
            dex_caught += 1
            dex_seen += 1
        elif pokedex[dk] == "seen":
            dex_seen += 1
    print(Fore.WHITE + "  Pokedex: " + Fore.GREEN + Style.BRIGHT + str(dex_caught) + " caught" + RESET + Fore.WHITE + " / " + Fore.YELLOW + str(dex_seen) + " seen" + RESET + Fore.WHITE + "  |  Trainers Defeated: " + Fore.CYAN + Style.BRIGHT + str(len(defeated_trainers)) + "/" + str(len(npc_trainers)) + RESET)
    print()

    action = input(PROMPT_COLOR + "  Enter your choice (1-5): " + RESET)

    # ── EXIT GAME ──
    if action == "5":
        clear()
        print()
        print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
        print(BORDER_COLOR + "  ║" + TITLE_COLOR + "        T H A N K S   F O R   P L A Y I N G    " + BORDER_COLOR + "║" + RESET)
        print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
        print()
        typewrite("  Great work out there, " + player_name + "!", 0.04)
        time.sleep(0.3)

        # Final stats
        print()
        print(BORDER_COLOR + "  ┌─────────────────────────────────────────────┐" + RESET)
        print(BORDER_COLOR + "  │" + TITLE_COLOR + "         YOUR ADVENTURE STATS                 " + BORDER_COLOR + "│" + RESET)
        print(BORDER_COLOR + "  ├─────────────────────────────────────────────┤" + RESET)

        # Party size
        print(BORDER_COLOR + "  │  " + Fore.WHITE + "Pokemon in Party:  " + Fore.CYAN + Style.BRIGHT + str(len(player_party)) + "/6" + RESET + BORDER_COLOR + "                       │" + RESET)

        # Pokedex stats
        exit_caught = 0
        exit_seen = 0
        for dk in pokedex:
            if pokedex[dk] == "caught":
                exit_caught += 1
                exit_seen += 1
            elif pokedex[dk] == "seen":
                exit_seen += 1
        print(BORDER_COLOR + "  │  " + Fore.WHITE + "Pokedex Caught:    " + Fore.GREEN + Style.BRIGHT + str(exit_caught) + "/" + str(len(pokedex)) + RESET + BORDER_COLOR + "                       │" + RESET)
        print(BORDER_COLOR + "  │  " + Fore.WHITE + "Pokedex Seen:      " + Fore.YELLOW + Style.BRIGHT + str(exit_seen) + "/" + str(len(pokedex)) + RESET + BORDER_COLOR + "                       │" + RESET)

        # Trainers defeated
        print(BORDER_COLOR + "  │  " + Fore.WHITE + "Trainers Defeated: " + Fore.MAGENTA + Style.BRIGHT + str(len(defeated_trainers)) + "/" + str(len(npc_trainers)) + RESET + BORDER_COLOR + "                       │" + RESET)

        # Highest level Pokemon
        best_level = 1
        best_name = ""
        for p in player_party:
            if p.get("level", 1) >= best_level:
                best_level = p.get("level", 1)
                best_name = p.get("nickname", p["name"])
        if best_name != "":
            bp_type = ""
            for p in player_party:
                if p.get("nickname", p["name"]) == best_name:
                    bp_type = p["type"].split("/")[0]
                    break
            bp_color = type_colors.get(bp_type, Fore.WHITE)
            print(BORDER_COLOR + "  │  " + Fore.WHITE + "Strongest Pokemon: " + bp_color + Style.BRIGHT + best_name + Fore.WHITE + " (Lv." + str(best_level) + ")" + RESET + BORDER_COLOR + "    │" + RESET)

        print(BORDER_COLOR + "  └─────────────────────────────────────────────┘" + RESET)
        print()
        time.sleep(0.5)
        typewrite("  See you next time, trainer!", 0.03)
        print()
        print(BORDER_COLOR + "  ═══════════════════════════════════════════════" + RESET)
        print()
        break

    # ──────────────────────────────────────────────────────
    #  VIEW PARTY
    # ──────────────────────────────────────────────────────
    # Shows all Pokemon in the player's party with:
    #   - Name (or nickname) colored by type
    #   - Level, type, XP progress
    #   - Colored health bar
    #   - Moves list with type-colored names
    #   - Fainted Pokemon shown in red
    # ──────────────────────────────────────────────────────
    elif action == "2":
        clear()
        print()
        print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
        print(BORDER_COLOR + "  ║" + TITLE_COLOR + "             Y O U R   P A R T Y               " + BORDER_COLOR + "║" + RESET)
        print(BORDER_COLOR + "  ║" + Fore.WHITE + "         " + player_name + "'s Pokemon Team                  " + BORDER_COLOR + "║" + RESET)
        print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
        print()

        i = 0
        for p in player_party:
            p_display = p.get("nickname", p["name"])
            p_type = p["type"].split("/")[0]
            p_color = type_colors.get(p_type, Fore.WHITE)

            # Species name in parentheses if there's a nickname
            species_str = ""
            if "nickname" in p:
                species_str = Fore.WHITE + " (" + p["name"] + ")" + RESET

            # Number + name line
            print(BORDER_COLOR + "  ┌─────────────────────────────────────────────┐" + RESET)
            print(BORDER_COLOR + "  │ " + MENU_COLOR + str(i + 1) + ". " + p_color + Style.BRIGHT + p_display + RESET + species_str + Fore.WHITE + "  Lv." + str(p.get("level", 1)) + RESET)

            # Type line
            print(BORDER_COLOR + "  │   " + Fore.WHITE + "Type: " + p_color + p["type"].title() + RESET)

            # Health bar
            if p["hp"] == 0:
                # Fainted
                bar_str = Fore.RED + "░" * 20 + RESET
                hp_str = FAINT_COLOR + "FAINTED" + RESET
                print(BORDER_COLOR + "  │   " + Fore.WHITE + "HP:   " + bar_str + "  " + hp_str)
            else:
                # Use draw_health_bar logic inline for alignment inside the box
                hp_pct = p["hp"] / p["max_hp"]
                if hp_pct > 0.5:
                    bar_c = Fore.GREEN + Style.BRIGHT
                elif hp_pct > 0.25:
                    bar_c = Fore.YELLOW + Style.BRIGHT
                else:
                    bar_c = Fore.RED + Style.BRIGHT
                filled = int(p["hp"] * 20 / p["max_hp"])
                bar_str = bar_c + "█" * filled + Fore.WHITE + "░" * (20 - filled) + RESET
                hp_str = bar_c + str(p["hp"]) + "/" + str(p["max_hp"]) + " HP" + RESET
                print(BORDER_COLOR + "  │   " + Fore.WHITE + "HP:   " + bar_str + "  " + hp_str)

            # XP progress
            current_xp = p.get("xp", 0)
            current_lvl = p.get("level", 1)
            # Find XP needed for next level
            next_xp = "MAX"
            for threshold in level_thresholds:
                if threshold[0] == current_lvl + 1:
                    next_xp = str(threshold[1])
                    break
            print(BORDER_COLOR + "  │   " + Fore.WHITE + "XP:   " + Fore.CYAN + str(current_xp) + Fore.WHITE + " / " + Fore.CYAN + next_xp + RESET)

            # Moves
            move_names = list(p["moveset"].keys())
            moves_str = ""
            for m in move_names:
                m_type = p["moveset"][m]["type"]
                m_color = type_colors.get(m_type, Fore.WHITE)
                m_dmg = str(p["moveset"][m]["damage"])
                if moves_str != "":
                    moves_str = moves_str + Fore.WHITE + "  |  "
                moves_str = moves_str + m_color + m.title() + Fore.WHITE + " (" + m_dmg + ")"
            print(BORDER_COLOR + "  │   " + Fore.WHITE + "Moves: " + moves_str + RESET)

            print(BORDER_COLOR + "  └─────────────────────────────────────────────┘" + RESET)
            print()
            i += 1

        # Party count
        print(Fore.WHITE + "  Party: " + str(len(player_party)) + "/6 Pokemon" + RESET)
        print()
        input(PROMPT_COLOR + "  Press Enter to continue..." + RESET)

    # ──────────────────────────────────────────────────────
    #  POKEDEX
    # ──────────────────────────────────────────────────────
    # Shows every Pokemon in the game with their status:
    #   - "caught"  (green checkmark)  — in your party
    #   - "seen"    (yellow eye)       — encountered but not caught
    #   - "unseen"  (grey question mark) — never encountered
    # For caught/seen Pokemon, shows type and description.
    # For unseen, shows "???" placeholders.
    # Also shows a summary count at the bottom.
    # ──────────────────────────────────────────────────────
    elif action == "3":
        clear()
        print()
        print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
        print(BORDER_COLOR + "  ║" + Fore.MAGENTA + Style.BRIGHT + "              P O K E D E X                    " + BORDER_COLOR + "║" + RESET)
        print(BORDER_COLOR + "  ║" + Fore.WHITE + "          " + player_name + "'s Pokemon Encyclopedia          " + BORDER_COLOR + "║" + RESET)
        print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
        print()

        # Counters for summary
        seen_count = 0
        caught_count = 0
        total_count = len(pokedex)

        # Loop through every Pokemon in the database in order
        entry_num = 1
        for db_key in pokemon_db:
            template = pokemon_db[db_key]
            poke_name = template["name"]
            status = pokedex.get(poke_name, "unseen")

            # Count for summary
            if status == "caught":
                caught_count = caught_count + 1
                seen_count = seen_count + 1
            elif status == "seen":
                seen_count = seen_count + 1

            # Get type info
            p_type = template["type"].split("/")[0]
            p_color = type_colors.get(p_type, Fore.WHITE)

            # Status icon + color
            if status == "caught":
                icon = Fore.GREEN + Style.BRIGHT + " [CAUGHT]" + RESET
            elif status == "seen":
                icon = Fore.YELLOW + Style.BRIGHT + "   [SEEN]" + RESET
            else:
                icon = Fore.WHITE + " [??????]" + RESET

            # Entry number (padded to 2 digits)
            num_str = str(entry_num)
            if entry_num < 10:
                num_str = " " + num_str

            # Print entry
            if status == "unseen":
                # Mystery entry — hide name, type, description
                print(BORDER_COLOR + "  ┌─────────────────────────────────────────────┐" + RESET)
                print(BORDER_COLOR + "  │ " + Fore.WHITE + "#" + num_str + "  " + Fore.WHITE + Style.DIM + "???????????" + RESET + "              " + icon + BORDER_COLOR + "  │" + RESET)
                print(BORDER_COLOR + "  │   " + Fore.WHITE + Style.DIM + "Type: ???    |    ???" + RESET + BORDER_COLOR + "                     │" + RESET)
                print(BORDER_COLOR + "  └─────────────────────────────────────────────┘" + RESET)
            else:
                # Revealed entry — show name, type, description
                print(BORDER_COLOR + "  ┌─────────────────────────────────────────────┐" + RESET)
                print(BORDER_COLOR + "  │ " + Fore.WHITE + "#" + num_str + "  " + p_color + Style.BRIGHT + poke_name + RESET + "              " + icon + BORDER_COLOR + "  │" + RESET)
                print(BORDER_COLOR + "  │   " + Fore.WHITE + "Type: " + p_color + template["type"].title() + RESET + BORDER_COLOR + "                            │" + RESET)

                # Description — wrap it if needed (keep it simple, just print)
                desc = template.get("desc", "No data available.")
                print(BORDER_COLOR + "  │   " + Fore.WHITE + Style.DIM + desc[:42] + RESET + BORDER_COLOR + "  │" + RESET)
                if len(desc) > 42:
                    print(BORDER_COLOR + "  │   " + Fore.WHITE + Style.DIM + desc[42:84] + RESET + BORDER_COLOR + "  │" + RESET)

                print(BORDER_COLOR + "  └─────────────────────────────────────────────┘" + RESET)

            entry_num = entry_num + 1

        # Summary at the bottom
        print()
        print(BORDER_COLOR + "  ═══════════════════════════════════════════════" + RESET)
        print("  " + Fore.GREEN + Style.BRIGHT + "Caught: " + str(caught_count) + "/" + str(total_count) + RESET
              + "   " + Fore.YELLOW + Style.BRIGHT + "Seen: " + str(seen_count) + "/" + str(total_count) + RESET
              + "   " + Fore.WHITE + "Total: " + str(total_count) + RESET)
        print(BORDER_COLOR + "  ═══════════════════════════════════════════════" + RESET)
        print()
        input(PROMPT_COLOR + "  Press Enter to continue..." + RESET)

    # ──────────────────────────────────────────────────────
    #  POKEMON CENTER (HEALING)
    # ──────────────────────────────────────────────────────
    # Heals all Pokemon in the party to full HP.
    # Shows a bordered screen with nurse dialogue,
    # individual healing progress per Pokemon, and
    # dramatic pauses.
    # ──────────────────────────────────────────────────────
    elif action == "4":
        clear()
        print()
        print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
        print(BORDER_COLOR + "  ║" + HEAL_COLOR + "            P O K E M O N   C E N T E R        " + BORDER_COLOR + "║" + RESET)
        print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
        print()

        typewrite("  Nurse Joy: Welcome to the Pokemon Center!", 0.03)
        time.sleep(0.3)
        typewrite("  Nurse Joy: Let me take your Pokemon for a moment.", 0.03)
        time.sleep(0.5)

        print()
        print(BORDER_COLOR + "  ─────────────────────────────────────────────" + RESET)

        # Heal each Pokemon one by one with a visual
        all_full = True
        for p in player_party:
            p_display = p.get("nickname", p["name"])
            p_type = p["type"].split("/")[0]
            p_color = type_colors.get(p_type, Fore.WHITE)

            if p["hp"] == p["max_hp"]:
                print("  " + p_color + p_display + RESET + Fore.WHITE + " ... already healthy!" + RESET)
                time.sleep(0.3)
            else:
                all_full = False
                old_hp = p["hp"]
                p["hp"] = p["max_hp"]
                print("  " + p_color + p_display + RESET + Fore.WHITE + " ... " + Fore.RED + str(old_hp) + RESET + Fore.WHITE + " -> " + HEAL_COLOR + str(p["hp"]) + " HP" + RESET + "  " + HEAL_COLOR + "Healed!" + RESET)
                time.sleep(0.4)

        print(BORDER_COLOR + "  ─────────────────────────────────────────────" + RESET)
        print()
        time.sleep(0.3)

        if all_full:
            typewrite("  Nurse Joy: Your Pokemon are already in perfect health!", 0.03)
        else:
            typewrite("  Nurse Joy: Your Pokemon are all healed up!", 0.03)
            time.sleep(0.2)
            typewrite("  Nurse Joy: We hope to see you again!", 0.03)

        print()
        input(PROMPT_COLOR + "  Press Enter to continue..." + RESET)

    # ──────────────────────────────────────────────────────
    #  EXPLORE — AREA SELECTION + WILD ENCOUNTER SPAWN
    # ──────────────────────────────────────────────────────
    # Player picks an area to explore from the area_data.
    # A random wild Pokemon is spawned from that area's pool.
    # The wild Pokemon's ASCII art is shown with a dramatic
    # encounter screen. Pokedex is updated to "seen".
    # The first alive Pokemon in the party is auto-selected
    # as the active battler.
    # ──────────────────────────────────────────────────────
    elif action == "1":
        # Check if all Pokemon have fainted
        if all(p["hp"] == 0 for p in player_party):
            print(ERROR_COLOR + "\n  All your Pokemon have fainted! Go heal them first." + RESET)
            time.sleep(1.5)
            continue

        # ── AREA SELECTION SCREEN ──
        clear()
        print()
        print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
        print(BORDER_COLOR + "  ║" + TITLE_COLOR + "         W H E R E   T O   G O ?               " + BORDER_COLOR + "║" + RESET)
        print(BORDER_COLOR + "  ╠═══════════════════════════════════════════════╣" + RESET)
        print(BORDER_COLOR + "  ║                                               ║" + RESET)

        # Print each area as a menu option
        for area_key in area_data:
            area = area_data[area_key]
            a_color = area["color"]
            print(BORDER_COLOR + "  ║  " + MENU_COLOR + "[" + area_key + "] " + a_color + Style.BRIGHT + area["name"] + RESET)
            print(BORDER_COLOR + "  ║      " + Fore.WHITE + Style.DIM + area["description"] + RESET)
            # Show which Pokemon can be found (only if seen/caught in pokedex)
            pokemon_preview = ""
            for wk in area["wild_pokemon"]:
                wname = pokemon_db[wk]["name"]
                wstatus = pokedex.get(wname, "unseen")
                if wstatus == "unseen":
                    pokemon_preview = pokemon_preview + Fore.WHITE + Style.DIM + "??? " + RESET
                else:
                    wtype = pokemon_db[wk]["type"].split("/")[0]
                    wcolor = type_colors.get(wtype, Fore.WHITE)
                    pokemon_preview = pokemon_preview + wcolor + wname + " " + RESET
            print(BORDER_COLOR + "  ║      " + Fore.WHITE + "Pokemon: " + pokemon_preview + RESET)
            print(BORDER_COLOR + "  ║                                               ║" + RESET)

        print(BORDER_COLOR + "  ║  " + Fore.RED + Style.BRIGHT + "[0] " + Fore.WHITE + "Go Back" + RESET)
        print(BORDER_COLOR + "  ║                                               ║" + RESET)
        print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
        print()

        area_choice = input(PROMPT_COLOR + "  Choose an area (1-3, or 0 to go back): " + RESET)

        # Validate area choice
        if area_choice == "0":
            continue
        if area_choice not in area_data:
            print(ERROR_COLOR + "  Invalid area choice!" + RESET)
            time.sleep(1)
            continue

        chosen_area = area_data[area_choice]

        # ──────────────────────────────────────────────────
        #  NPC TRAINER ENCOUNTER CHECK
        # ──────────────────────────────────────────────────
        # Before spawning a wild Pokemon, check if there is
        # an undefeated NPC trainer for this area. If so,
        # roll the trainer_chance. If it triggers, the player
        # fights the trainer instead of a wild Pokemon.
        # Trainer battles have NO Catch and NO Run options.
        # On victory, reward_xp is given to ALL party Pokemon
        # and the trainer is added to defeated_trainers so
        # they don't appear again.
        # ──────────────────────────────────────────────────

        available_trainer_key = None
        for t_key in npc_trainers:
            t_data = npc_trainers[t_key]
            if t_data["area"] == area_choice and t_key not in defeated_trainers:
                available_trainer_key = t_key
                break

        if available_trainer_key is not None and random.random() < chosen_area["trainer_chance"]:
            trainer = npc_trainers[available_trainer_key]

            # ── NPC ENCOUNTER SCREEN ──
            clear()
            print()
            print(chosen_area["color"] + "  ~ " + chosen_area["name"] + " ~" + RESET)
            print()
            print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
            print(BORDER_COLOR + "  ║" + trainer["color"] + "       T R A I N E R   B A T T L E !          " + BORDER_COLOR + "║" + RESET)
            print(BORDER_COLOR + "  ║" + Fore.WHITE + "       " + trainer["name"] + " wants to battle!         " + BORDER_COLOR + "║" + RESET)
            print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
            print()
            time.sleep(0.5)

            # Trainer intro dialogue lines
            for intro_line in trainer["intro"]:
                typewrite("  " + trainer["color"] + trainer["name"] + ": " + RESET + Fore.WHITE + intro_line, 0.03)
                time.sleep(0.5)

            print()
            print(BORDER_COLOR + "  ═══════════════════════════════════════════════" + RESET)
            time.sleep(0.5)

            # Create NPC party (deep copy from pokemon_db)
            npc_party = []
            for pk in trainer["party"]:
                t_template = pokemon_db[pk]
                t_moves = {}
                for m_name in t_template["moveset"]:
                    t_moves[m_name] = {
                        "damage": t_template["moveset"][m_name]["damage"],
                        "type":   t_template["moveset"][m_name]["type"]
                    }
                npc_mon = {
                    "name":    t_template["name"],
                    "type":    t_template["type"],
                    "max_hp":  t_template["max_hp"],
                    "hp":      t_template["hp"],
                    "xp":      0,
                    "level":   1,
                    "moveset": t_moves
                }
                npc_party.append(npc_mon)
                if pokedex.get(npc_mon["name"], "unseen") == "unseen":
                    pokedex[npc_mon["name"]] = "seen"

            # Select first alive player Pokemon
            active_idx = 0
            pi = 0
            for p in player_party:
                if p["hp"] > 0:
                    active_idx = pi
                    break
                pi += 1

            active_mon = player_party[active_idx]
            active_display = active_mon.get("nickname", active_mon["name"])
            active_type = active_mon["type"].split("/")[0]
            active_color = type_colors.get(active_type, Fore.WHITE)

            typewrite("  Go! " + active_color + Style.BRIGHT + active_display + RESET + "!", 0.03)
            time.sleep(0.3)

            # NPC sends out first Pokemon
            npc_idx = 0
            npc_active = npc_party[npc_idx]
            npc_a_type = npc_active["type"].split("/")[0]
            npc_a_color = type_colors.get(npc_a_type, Fore.WHITE)

            typewrite("  " + trainer["color"] + trainer["name"] + RESET + " sent out " + npc_a_color + Style.BRIGHT + npc_active["name"] + RESET + "!", 0.03)
            time.sleep(0.5)

            # ── NPC BATTLE LOOP ──
            npc_battle_over = False
            player_won_npc = False

            while not npc_battle_over:
                active_mon = player_party[active_idx]

                # ── PLAYER FAINT CHECK ──
                if active_mon["hp"] == 0:
                    active_display = active_mon.get("nickname", active_mon["name"])
                    print()
                    print(FAINT_COLOR + "  " + active_display + " fainted!" + RESET)
                    time.sleep(0.8)

                    alive_indices = []
                    ai = 0
                    while ai < len(player_party):
                        if player_party[ai]["hp"] > 0:
                            alive_indices.append(ai)
                        ai += 1

                    if len(alive_indices) == 0:
                        print()
                        print(FAINT_COLOR + "  You have no more Pokemon!" + RESET)
                        typewrite("  You blacked out...", 0.03)
                        time.sleep(1.0)
                        npc_battle_over = True
                        break

                    # Force switch menu
                    print()
                    print(BORDER_COLOR + "  ┌─────────────────────────────────────────┐" + RESET)
                    print(BORDER_COLOR + "  │" + TITLE_COLOR + "   Choose your next Pokemon:             " + BORDER_COLOR + "│" + RESET)
                    print(BORDER_COLOR + "  ├─────────────────────────────────────────┤" + RESET)
                    for ai in alive_indices:
                        sw_p = player_party[ai]
                        sw_display = sw_p.get("nickname", sw_p["name"])
                        sw_type = sw_p["type"].split("/")[0]
                        sw_c = type_colors.get(sw_type, Fore.WHITE)
                        print(BORDER_COLOR + "  │  " + MENU_COLOR + "[" + str(ai + 1) + "] " + sw_c + Style.BRIGHT + sw_display + RESET + Fore.WHITE + "  " + str(sw_p["hp"]) + "/" + str(sw_p["max_hp"]) + " HP  Lv." + str(sw_p.get("level", 1)) + RESET + BORDER_COLOR + "  │" + RESET)
                    print(BORDER_COLOR + "  └─────────────────────────────────────────┘" + RESET)

                    while True:
                        try:
                            sw_choice = int(input(PROMPT_COLOR + "  Enter number: " + RESET)) - 1
                            if sw_choice in alive_indices:
                                active_idx = sw_choice
                                active_mon = player_party[active_idx]
                                active_display = active_mon.get("nickname", active_mon["name"])
                                active_type = active_mon["type"].split("/")[0]
                                active_color = type_colors.get(active_type, Fore.WHITE)
                                print()
                                typewrite("  Go! " + active_color + Style.BRIGHT + active_display + RESET + "!", 0.03)
                                time.sleep(0.5)
                                break
                        except ValueError:
                            pass
                        print(ERROR_COLOR + "  Invalid choice." + RESET)

                if active_mon["hp"] == 0:
                    break

                # ── NPC POKEMON FAINT → SEND NEXT ──
                if npc_active["hp"] == 0:
                    npc_idx = npc_idx + 1
                    if npc_idx >= len(npc_party):
                        player_won_npc = True
                        npc_battle_over = True
                        break
                    npc_active = npc_party[npc_idx]
                    npc_a_type = npc_active["type"].split("/")[0]
                    npc_a_color = type_colors.get(npc_a_type, Fore.WHITE)
                    print()
                    typewrite("  " + trainer["color"] + trainer["name"] + RESET + " sent out " + npc_a_color + Style.BRIGHT + npc_active["name"] + RESET + "!", 0.03)
                    time.sleep(0.5)
                    if pokedex.get(npc_active["name"], "unseen") == "unseen":
                        pokedex[npc_active["name"]] = "seen"

                # ── TRAINER BATTLE HUD ──
                clear()
                print()
                print(chosen_area["color"] + "  ~ " + chosen_area["name"] + " ~ TRAINER BATTLE" + RESET)
                print(trainer["color"] + "  VS " + trainer["name"] + " (" + trainer["title"] + ")" + RESET)
                print()
                print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
                print(BORDER_COLOR + "  ║" + RESET)
                draw_health_bar(npc_active, "  ENEMY")
                print(BORDER_COLOR + "  ║" + RESET)
                print(BORDER_COLOR + "  ║                    VS                        ║" + RESET)
                print(BORDER_COLOR + "  ║" + RESET)
                draw_health_bar(player_party[active_idx], "  YOUR")
                print(BORDER_COLOR + "  ║" + RESET)
                print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
                print()

                # Show trainer's remaining Pokemon count
                npc_remaining = 0
                for np_check in npc_party:
                    if np_check["hp"] > 0:
                        npc_remaining = npc_remaining + 1
                print(Fore.WHITE + "  " + trainer["name"] + "'s Pokemon remaining: " + Fore.YELLOW + Style.BRIGHT + str(npc_remaining) + "/" + str(len(npc_party)) + RESET)
                print()

                # ── TRAINER BATTLE MENU (no Catch, no Run) ──
                print(BORDER_COLOR + "  ┌─────────────────────────────────────────┐" + RESET)
                print(BORDER_COLOR + "  │ " + Fore.RED + Style.BRIGHT + " [A]" + Fore.WHITE + " Attack    " + Fore.CYAN + Style.BRIGHT + "[S]" + Fore.WHITE + " Switch              " + BORDER_COLOR + "│" + RESET)
                print(BORDER_COLOR + "  └─────────────────────────────────────────┘" + RESET)

                tb_choice = input(PROMPT_COLOR + "  Option: " + RESET).lower().strip()
                turn_ended = False

                # ── SWITCH ──
                if tb_choice == "s":
                    print()
                    print(BORDER_COLOR + "  ┌─────────────────────────────────────────┐" + RESET)
                    print(BORDER_COLOR + "  │" + TITLE_COLOR + "   Switch Pokemon:                       " + BORDER_COLOR + "│" + RESET)
                    print(BORDER_COLOR + "  ├─────────────────────────────────────────┤" + RESET)

                    si = 0
                    for p in player_party:
                        p_display = p.get("nickname", p["name"])
                        p_type = p["type"].split("/")[0]
                        p_color = type_colors.get(p_type, Fore.WHITE)
                        if p["hp"] == 0:
                            status_str = FAINT_COLOR + "FAINTED" + RESET
                        else:
                            status_str = Fore.WHITE + str(p["hp"]) + "/" + str(p["max_hp"]) + " HP" + RESET
                        marker = ""
                        if si == active_idx:
                            marker = Fore.YELLOW + " <current>" + RESET
                        print(BORDER_COLOR + "  │  " + MENU_COLOR + "[" + str(si + 1) + "] " + p_color + p_display + RESET + "  " + status_str + marker + BORDER_COLOR + "  │" + RESET)
                        si += 1

                    print(BORDER_COLOR + "  └─────────────────────────────────────────┘" + RESET)

                    try:
                        sw_idx = int(input(PROMPT_COLOR + "  Switch to (number): " + RESET)) - 1
                        if 0 <= sw_idx < len(player_party) and player_party[sw_idx]["hp"] > 0 and sw_idx != active_idx:
                            old_display = active_mon.get("nickname", active_mon["name"])
                            active_idx = sw_idx
                            active_mon = player_party[active_idx]
                            new_display = active_mon.get("nickname", active_mon["name"])
                            new_type = active_mon["type"].split("/")[0]
                            new_color = type_colors.get(new_type, Fore.WHITE)
                            print()
                            typewrite("  Come back, " + old_display + "!", 0.03)
                            time.sleep(0.3)
                            typewrite("  Go! " + new_color + Style.BRIGHT + new_display + RESET + "!", 0.03)
                            time.sleep(0.5)
                            turn_ended = True
                        elif sw_idx == active_idx:
                            print(Fore.WHITE + "  " + active_mon.get("nickname", active_mon["name"]) + " is already in battle!" + RESET)
                            time.sleep(0.8)
                        else:
                            print(ERROR_COLOR + "  Can't switch to that Pokemon!" + RESET)
                            time.sleep(0.8)
                    except ValueError:
                        print(ERROR_COLOR + "  Invalid input." + RESET)
                        time.sleep(0.5)

                # ── ATTACK ──
                elif tb_choice == "a":
                    print()
                    print(BORDER_COLOR + "  ┌─────────────────────────────────────────┐" + RESET)
                    print(BORDER_COLOR + "  │" + TITLE_COLOR + "   Choose a move:                        " + BORDER_COLOR + "│" + RESET)
                    print(BORDER_COLOR + "  ├─────────────────────────────────────────┤" + RESET)

                    move_keys = list(player_party[active_idx]["moveset"].keys())
                    m_idx = 1
                    for mk in move_keys:
                        m_data = player_party[active_idx]["moveset"][mk]
                        m_type = m_data["type"]
                        m_color = type_colors.get(m_type, Fore.WHITE)
                        m_dmg = str(m_data["damage"])
                        print(BORDER_COLOR + "  │  " + MENU_COLOR + "[" + str(m_idx) + "] " + m_color + Style.BRIGHT + mk.title() + RESET + Fore.WHITE + "  (Type: " + m_color + m_type.title() + Fore.WHITE + " | Dmg: " + m_dmg + ")" + RESET + BORDER_COLOR + "  │" + RESET)
                        m_idx += 1

                    print(BORDER_COLOR + "  └─────────────────────────────────────────┘" + RESET)

                    atk_input = input(PROMPT_COLOR + "  Move number (or name): " + RESET).strip()

                    chosen_move = None
                    try:
                        atk_num = int(atk_input)
                        if 1 <= atk_num <= len(move_keys):
                            chosen_move = move_keys[atk_num - 1]
                    except ValueError:
                        pass

                    if chosen_move is None:
                        atk_lower = atk_input.lower()
                        if atk_lower in player_party[active_idx]["moveset"]:
                            chosen_move = atk_lower

                    if chosen_move is not None:
                        print()
                        perform_attack(player_party[active_idx], npc_active, chosen_move)
                        turn_ended = True
                    else:
                        print(ERROR_COLOR + "  Invalid move!" + RESET)
                        time.sleep(0.5)

                else:
                    print(ERROR_COLOR + "  Invalid option! Use A or S." + RESET)
                    time.sleep(0.5)

                # ── NPC TURN ──
                if turn_ended and npc_active["hp"] > 0:
                    time.sleep(0.5)
                    print()
                    print(BORDER_COLOR + "  ─────────────────────────────────────────" + RESET)
                    npc_move = random.choice(list(npc_active["moveset"].keys()))
                    perform_attack(npc_active, player_party[active_idx], npc_move)
                    print(BORDER_COLOR + "  ─────────────────────────────────────────" + RESET)
                    time.sleep(0.8)

            # ── END OF NPC BATTLE ──
            print()
            if player_won_npc:
                print(WIN_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
                print(WIN_COLOR + "  ║     ★  T R A I N E R   D E F E A T E D  ★    ║" + RESET)
                print(WIN_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
                print()
                typewrite("  " + trainer["color"] + trainer["name"] + ": " + RESET + Fore.WHITE + trainer["win_line"], 0.03)
                time.sleep(0.5)

                # Award XP to ALL party Pokemon
                reward = trainer["reward_xp"]
                print()
                print(Fore.CYAN + "  All your Pokemon gained " + Fore.YELLOW + Style.BRIGHT + str(reward) + " XP" + RESET + Fore.CYAN + " from the battle!" + RESET)
                time.sleep(0.5)

                for rp in player_party:
                    rp["xp"] = rp.get("xp", 0) + reward
                    check_level_up(rp)

                defeated_trainers.append(available_trainer_key)
            else:
                print()
                typewrite("  " + trainer["color"] + trainer["name"] + ": " + RESET + Fore.WHITE + trainer["lose_line"], 0.03)
                time.sleep(1.0)

            print()
            input(PROMPT_COLOR + "  Press Enter to continue..." + RESET)
            continue

        # ── SPAWN WILD POKEMON ──
        # Pick a random Pokemon from this area's pool
        wild_key = random.choice(chosen_area["wild_pokemon"])

        template = pokemon_db[wild_key]

        # Deep-copy the template (same pattern as starter creation)
        new_moves = {}
        for m_name in template["moveset"]:
            new_moves[m_name] = {
                "damage": template["moveset"][m_name]["damage"],
                "type":   template["moveset"][m_name]["type"]
            }
        wild_mon = {
            "name":    template["name"],
            "type":    template["type"],
            "max_hp":  template["max_hp"],
            "hp":      template["hp"],
            "xp":      0,
            "level":   1,
            "moveset": new_moves
        }

        # Update Pokedex — mark as "seen" if not already caught
        if pokedex.get(wild_mon["name"], "unseen") != "caught":
            pokedex[wild_mon["name"]] = "seen"

        # ── ENCOUNTER SCREEN ──
        clear()
        wild_type = wild_mon["type"].split("/")[0]
        wild_color = type_colors.get(wild_type, Fore.WHITE)

        print()
        print(chosen_area["color"] + "  ~ " + chosen_area["name"] + " ~" + RESET)
        print()
        print(BORDER_COLOR + "  ═══════════════════════════════════════════════" + RESET)

        # Show the wild Pokemon's ASCII art
        if "art" in template:
            art_lines = template["art"].split("\n")
            for line in art_lines:
                print(wild_color + line + RESET)

        print(BORDER_COLOR + "  ═══════════════════════════════════════════════" + RESET)
        print()

        # Dramatic encounter message
        typewrite("  A wild " + wild_color + Style.BRIGHT + wild_mon["name"] + RESET + " appeared!", 0.04)
        time.sleep(0.8)

        # ── SELECT FIRST ALIVE POKEMON ──
        active_idx = 0
        i = 0
        for p in player_party:
            if p["hp"] > 0:
                active_idx = i
                break
            i += 1

        active_mon = player_party[active_idx]
        active_display = active_mon.get("nickname", active_mon["name"])
        active_type = active_mon["type"].split("/")[0]
        active_color = type_colors.get(active_type, Fore.WHITE)

        typewrite("  Go! " + active_color + Style.BRIGHT + active_display + RESET + "!", 0.03)
        time.sleep(0.5)

        # ──────────────────────────────────────────────────
        #  WILD BATTLE LOOP
        # ──────────────────────────────────────────────────
        # Full battle system with:
        #   - Bordered battle HUD with health bars
        #   - Colored move selection menu
        #   - Catch with Pokeball wobble animation
        #   - Switch Pokemon with party list
        #   - Run option
        #   - Enemy counter-attacks
        #   - Faint handling + forced switch
        #   - Victory message on win
        # ──────────────────────────────────────────────────

        battle_over = False

        while wild_mon["hp"] > 0 and not battle_over:
            active_mon = player_party[active_idx]

            # ── FAINT CHECK: if active Pokemon fainted, force switch ──
            if active_mon["hp"] == 0:
                active_display = active_mon.get("nickname", active_mon["name"])
                active_type = active_mon["type"].split("/")[0]
                active_c = type_colors.get(active_type, Fore.WHITE)

                print()
                print(FAINT_COLOR + "  " + active_display + " fainted!" + RESET)
                time.sleep(0.8)

                # Find alive Pokemon
                alive_indices = []
                idx = 0
                while idx < len(player_party):
                    if player_party[idx]["hp"] > 0:
                        alive_indices.append(idx)
                    idx += 1

                # If none alive, battle lost
                if len(alive_indices) == 0:
                    print()
                    print(FAINT_COLOR + "  You have no more Pokemon!" + RESET)
                    typewrite("  You blacked out and ran back to safety...", 0.03)
                    time.sleep(1.5)
                    battle_over = True
                    break

                # Show switch menu
                print()
                print(BORDER_COLOR + "  ┌─────────────────────────────────────────┐" + RESET)
                print(BORDER_COLOR + "  │" + TITLE_COLOR + "   Choose your next Pokemon:             " + BORDER_COLOR + "│" + RESET)
                print(BORDER_COLOR + "  ├─────────────────────────────────────────┤" + RESET)
                for idx in alive_indices:
                    sw_p = player_party[idx]
                    sw_display = sw_p.get("nickname", sw_p["name"])
                    sw_type = sw_p["type"].split("/")[0]
                    sw_color = type_colors.get(sw_type, Fore.WHITE)
                    print(BORDER_COLOR + "  │  " + MENU_COLOR + "[" + str(idx + 1) + "] " + sw_color + Style.BRIGHT + sw_display + RESET + Fore.WHITE + "  " + str(sw_p["hp"]) + "/" + str(sw_p["max_hp"]) + " HP  Lv." + str(sw_p.get("level", 1)) + RESET + BORDER_COLOR + "  │" + RESET)
                print(BORDER_COLOR + "  └─────────────────────────────────────────┘" + RESET)

                # Get valid switch choice
                while True:
                    try:
                        sw_choice = int(input(PROMPT_COLOR + "  Enter number: " + RESET)) - 1
                        if sw_choice in alive_indices:
                            active_idx = sw_choice
                            active_mon = player_party[active_idx]
                            active_display = active_mon.get("nickname", active_mon["name"])
                            active_type = active_mon["type"].split("/")[0]
                            active_color = type_colors.get(active_type, Fore.WHITE)
                            print()
                            typewrite("  Go! " + active_color + Style.BRIGHT + active_display + RESET + "!", 0.03)
                            time.sleep(0.5)
                            break
                    except ValueError:
                        pass
                    print(ERROR_COLOR + "  Invalid choice." + RESET)

            # If battle ended due to blackout
            if active_mon["hp"] == 0:
                break

            # ── BATTLE HUD ──
            # Clear and draw the bordered battle screen
            clear()
            print()
            print(chosen_area["color"] + "  ~ " + chosen_area["name"] + " ~ WILD BATTLE" + RESET)
            print()
            print(BORDER_COLOR + "  ╔═══════════════════════════════════════════════╗" + RESET)
            print(BORDER_COLOR + "  ║" + RESET)

            # Wild Pokemon health bar (top)
            draw_health_bar(wild_mon, "  WILD")

            print(BORDER_COLOR + "  ║" + RESET)
            print(BORDER_COLOR + "  ║                    VS                        ║" + RESET)
            print(BORDER_COLOR + "  ║" + RESET)

            # Player Pokemon health bar (bottom)
            draw_health_bar(active_mon, "  YOUR")

            print(BORDER_COLOR + "  ║" + RESET)
            print(BORDER_COLOR + "  ╚═══════════════════════════════════════════════╝" + RESET)
            print()

            # ── BATTLE MENU ──
            print(BORDER_COLOR + "  ┌─────────────────────────────────────────┐" + RESET)
            print(BORDER_COLOR + "  │ " + Fore.RED + Style.BRIGHT + " [A]" + Fore.WHITE + " Attack    " + Fore.MAGENTA + Style.BRIGHT + "[C]" + Fore.WHITE + " Catch           " + BORDER_COLOR + "│" + RESET)
            print(BORDER_COLOR + "  │ " + Fore.CYAN + Style.BRIGHT + " [S]" + Fore.WHITE + " Switch    " + Fore.YELLOW + Style.BRIGHT + "[R]" + Fore.WHITE + " Run             " + BORDER_COLOR + "│" + RESET)
            print(BORDER_COLOR + "  └─────────────────────────────────────────┘" + RESET)

            b_choice = input(PROMPT_COLOR + "  Option: " + RESET).lower().strip()

            turn_ended = False

            # ── RUN ──
            if b_choice == "r":
                print()
                typewrite("  Got away safely!", 0.03)
                time.sleep(0.8)
                battle_over = True
                break

            # ── SWITCH ──
            elif b_choice == "s":
                print()
                print(BORDER_COLOR + "  ┌─────────────────────────────────────────┐" + RESET)
                print(BORDER_COLOR + "  │" + TITLE_COLOR + "   Switch Pokemon:                       " + BORDER_COLOR + "│" + RESET)
                print(BORDER_COLOR + "  ├─────────────────────────────────────────┤" + RESET)

                i = 0
                for p in player_party:
                    p_display = p.get("nickname", p["name"])
                    p_type = p["type"].split("/")[0]
                    p_color = type_colors.get(p_type, Fore.WHITE)
                    if p["hp"] == 0:
                        status_str = FAINT_COLOR + "FAINTED" + RESET
                    else:
                        status_str = Fore.WHITE + str(p["hp"]) + "/" + str(p["max_hp"]) + " HP" + RESET
                    # Mark current active with an arrow
                    marker = ""
                    if i == active_idx:
                        marker = Fore.YELLOW + " <current>" + RESET
                    print(BORDER_COLOR + "  │  " + MENU_COLOR + "[" + str(i + 1) + "] " + p_color + p_display + RESET + "  " + status_str + marker + BORDER_COLOR + "  │" + RESET)
                    i += 1

                print(BORDER_COLOR + "  └─────────────────────────────────────────┘" + RESET)

                try:
                    sw_idx = int(input(PROMPT_COLOR + "  Switch to (number): " + RESET)) - 1
                    if 0 <= sw_idx < len(player_party) and player_party[sw_idx]["hp"] > 0 and sw_idx != active_idx:
                        old_display = active_mon.get("nickname", active_mon["name"])
                        active_idx = sw_idx
                        active_mon = player_party[active_idx]
                        new_display = active_mon.get("nickname", active_mon["name"])
                        new_type = active_mon["type"].split("/")[0]
                        new_color = type_colors.get(new_type, Fore.WHITE)
                        print()
                        typewrite("  Come back, " + old_display + "!", 0.03)
                        time.sleep(0.3)
                        typewrite("  Go! " + new_color + Style.BRIGHT + new_display + RESET + "!", 0.03)
                        time.sleep(0.5)
                        turn_ended = True
                    elif sw_idx == active_idx:
                        print(Fore.WHITE + "  " + active_mon.get("nickname", active_mon["name"]) + " is already in battle!" + RESET)
                        time.sleep(0.8)
                    else:
                        print(ERROR_COLOR + "  Can't switch to that Pokemon!" + RESET)
                        time.sleep(0.8)
                except ValueError:
                    print(ERROR_COLOR + "  Invalid input." + RESET)
                    time.sleep(0.5)

            # ── CATCH ──
            elif b_choice == "c":
                if len(player_party) >= 6:
                    print()
                    print(ERROR_COLOR + "  Your party is full! (6/6)" + RESET)
                    print(Fore.WHITE + "  You can't catch any more Pokemon." + RESET)
                    time.sleep(1.2)
                else:
                    wild_display = wild_mon.get("nickname", wild_mon["name"])
                    print()
                    typewrite("  You threw a Pokeball at " + wild_color + Style.BRIGHT + wild_display + RESET + "!", 0.03)
                    time.sleep(0.5)

                    # Pokeball wobble animation
                    wobble_count = random.choice([1, 2, 3])
                    w = 0
                    while w < wobble_count:
                        print(CATCH_COLOR + "  . . . *wobble*" + RESET, end="")
                        time.sleep(0.7)
                        print()
                        w += 1

                    # Calculate catch chance
                    catch_prob = (wild_mon["max_hp"] - wild_mon["hp"]) / wild_mon["max_hp"]
                    total_chance = 0.3 + catch_prob

                    if random.random() < total_chance:
                        # Caught!
                        time.sleep(0.3)
                        print()
                        print(CATCH_COLOR + "  ★ ★ ★  GOTCHA!  ★ ★ ★" + RESET)
                        typewrite("  " + wild_color + Style.BRIGHT + wild_display + RESET + " was caught!", 0.04)
                        time.sleep(0.5)

                        # Update Pokedex
                        pokedex[wild_mon["name"]] = "caught"

                        # Nickname prompt
                        print()
                        print(PROMPT_COLOR + "  Give " + wild_display + " a nickname?" + RESET)
                        print(Fore.WHITE + "  (Press Enter to skip)" + RESET)
                        nn_input = input(PROMPT_COLOR + "  > " + RESET).strip()
                        if nn_input != "":
                            wild_mon["nickname"] = nn_input
                            print()
                            typewrite("  " + wild_color + Style.BRIGHT + nn_input + RESET + " joined your team!", 0.03)
                        else:
                            print()
                            typewrite("  " + wild_color + Style.BRIGHT + wild_display + RESET + " joined your team!", 0.03)

                        player_party.append(wild_mon)
                        time.sleep(1.0)
                        battle_over = True
                        break
                    else:
                        # Broke free
                        time.sleep(0.3)
                        print(ERROR_COLOR + "  Oh no! " + wild_display + " broke free!" + RESET)
                        time.sleep(0.5)
                        turn_ended = True

            # ── ATTACK ──
            elif b_choice == "a":
                # Show move selection menu
                print()
                print(BORDER_COLOR + "  ┌─────────────────────────────────────────┐" + RESET)
                print(BORDER_COLOR + "  │" + TITLE_COLOR + "   Choose a move:                        " + BORDER_COLOR + "│" + RESET)
                print(BORDER_COLOR + "  ├─────────────────────────────────────────┤" + RESET)

                move_keys = list(active_mon["moveset"].keys())
                m_idx = 1
                for mk in move_keys:
                    m_data = active_mon["moveset"][mk]
                    m_type = m_data["type"]
                    m_color = type_colors.get(m_type, Fore.WHITE)
                    m_dmg = str(m_data["damage"])
                    print(BORDER_COLOR + "  │  " + MENU_COLOR + "[" + str(m_idx) + "] " + m_color + Style.BRIGHT + mk.title() + RESET + Fore.WHITE + "  (Type: " + m_color + m_type.title() + Fore.WHITE + " | Dmg: " + m_dmg + ")" + RESET + BORDER_COLOR + "  │" + RESET)
                    m_idx += 1

                print(BORDER_COLOR + "  └─────────────────────────────────────────┘" + RESET)

                atk_input = input(PROMPT_COLOR + "  Move number (or name): " + RESET).strip()

                # Accept either number or name
                chosen_move = None
                # Try as number first
                try:
                    atk_num = int(atk_input)
                    if 1 <= atk_num <= len(move_keys):
                        chosen_move = move_keys[atk_num - 1]
                except ValueError:
                    pass

                # Try as name
                if chosen_move is None:
                    atk_lower = atk_input.lower()
                    if atk_lower in active_mon["moveset"]:
                        chosen_move = atk_lower

                if chosen_move is not None:
                    print()
                    perform_attack(active_mon, wild_mon, chosen_move)
                    turn_ended = True
                else:
                    print(ERROR_COLOR + "  Invalid move!" + RESET)
                    time.sleep(0.5)

            else:
                print(ERROR_COLOR + "  Invalid option! Use A, C, S, or R." + RESET)
                time.sleep(0.5)

            # ── ENEMY TURN ──
            # Wild Pokemon attacks back if the turn ended and it's still alive
            if turn_ended and wild_mon["hp"] > 0:
                time.sleep(0.5)
                print()
                print(BORDER_COLOR + "  ─────────────────────────────────────────" + RESET)
                wild_move = random.choice(list(wild_mon["moveset"].keys()))
                perform_attack(wild_mon, player_party[active_idx], wild_move)
                print(BORDER_COLOR + "  ─────────────────────────────────────────" + RESET)
                time.sleep(0.8)

            # ── VICTORY CHECK ──
            if wild_mon["hp"] == 0:
                print()
                print(WIN_COLOR + "  ╔═══════════════════════════════════════╗" + RESET)
                print(WIN_COLOR + "  ║        ★  V I C T O R Y  ★           ║" + RESET)
                print(WIN_COLOR + "  ╚═══════════════════════════════════════╝" + RESET)
                print()
                typewrite("  Wild " + wild_color + Style.BRIGHT + wild_mon["name"] + RESET + " fainted!", 0.03)
                time.sleep(0.5)

                # ── XP GAIN ──
                xp_gained = wild_mon["max_hp"]
                battle_active = player_party[active_idx]
                battle_active["xp"] = battle_active.get("xp", 0) + xp_gained
                ba_display = battle_active.get("nickname", battle_active["name"])
                ba_type = battle_active["type"].split("/")[0]
                ba_color = type_colors.get(ba_type, Fore.WHITE)
                print()
                print(Fore.CYAN + "  " + ba_color + Style.BRIGHT + ba_display + RESET + Fore.CYAN + " gained " + Fore.YELLOW + Style.BRIGHT + str(xp_gained) + " XP" + RESET + Fore.CYAN + "!" + RESET)
                time.sleep(0.5)
                check_level_up(battle_active)

                typewrite("  You won the battle!", 0.03)
                time.sleep(1.0)

        # End of battle — pause before returning to menu
        if not battle_over:
            # battle_over is False only if we exited the while loop
            # because wild_mon HP hit 0 (victory), which is already handled
            pass

        print()
        input(PROMPT_COLOR + "  Press Enter to continue..." + RESET)