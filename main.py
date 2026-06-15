import os
import sys
import time
import queue
import threading

# Ensure ANSI escape sequences are enabled in Windows Command Prompt
os.system('')

# List of all 118 elements with their precise IUPAC positions in the modern periodic table
elements = [
    {"num": 1, "sym": "H", "name": "Hydrogen", "row": 1, "col": 1},
    {"num": 2, "sym": "He", "name": "Helium", "row": 1, "col": 18},
    {"num": 3, "sym": "Li", "name": "Lithium", "row": 2, "col": 1},
    {"num": 4, "sym": "Be", "name": "Beryllium", "row": 2, "col": 2},
    {"num": 5, "sym": "B", "name": "Boron", "row": 2, "col": 13},
    {"num": 6, "sym": "C", "name": "Carbon", "row": 2, "col": 14},
    {"num": 7, "sym": "N", "name": "Nitrogen", "row": 2, "col": 15},
    {"num": 8, "sym": "O", "name": "Oxygen", "row": 2, "col": 16},
    {"num": 9, "sym": "F", "name": "Fluorine", "row": 2, "col": 17},
    {"num": 10, "sym": "Ne", "name": "Neon", "row": 2, "col": 18},
    {"num": 11, "sym": "Na", "name": "Sodium", "row": 3, "col": 1},
    {"num": 12, "sym": "Mg", "name": "Magnesium", "row": 3, "col": 2},
    {"num": 13, "sym": "Al", "name": "Aluminium", "row": 3, "col": 13},
    {"num": 14, "sym": "Si", "name": "Silicon", "row": 3, "col": 14},
    {"num": 15, "sym": "P", "name": "Phosphorus", "row": 3, "col": 15},
    {"num": 16, "sym": "S", "name": "Sulfur", "row": 3, "col": 16},
    {"num": 17, "sym": "Cl", "name": "Chlorine", "row": 3, "col": 17},
    {"num": 18, "sym": "Ar", "name": "Argon", "row": 3, "col": 18},
    {"num": 19, "sym": "K", "name": "Potassium", "row": 4, "col": 1},
    {"num": 20, "sym": "Ca", "name": "Calcium", "row": 4, "col": 2},
    {"num": 21, "sym": "Sc", "name": "Scandium", "row": 4, "col": 3},
    {"num": 22, "sym": "Ti", "name": "Titanium", "row": 4, "col": 4},
    {"num": 23, "sym": "V", "name": "Vanadium", "row": 4, "col": 5},
    {"num": 24, "sym": "Cr", "name": "Chromium", "row": 4, "col": 6},
    {"num": 25, "sym": "Mn", "name": "Manganese", "row": 4, "col": 7},
    {"num": 26, "sym": "Fe", "name": "Iron", "row": 4, "col": 8},
    {"num": 27, "sym": "Co", "name": "Cobalt", "row": 4, "col": 9},
    {"num": 28, "sym": "Ni", "name": "Nickel", "row": 4, "col": 10},
    {"num": 29, "sym": "Cu", "name": "Copper", "row": 4, "col": 11},
    {"num": 30, "sym": "Zn", "name": "Zinc", "row": 4, "col": 12},
    {"num": 31, "sym": "Ga", "name": "Gallium", "row": 4, "col": 13},
    {"num": 32, "sym": "Ge", "name": "Germanium", "row": 4, "col": 14},
    {"num": 33, "sym": "As", "name": "Arsenic", "row": 4, "col": 15},
    {"num": 34, "sym": "Se", "name": "Selenium", "row": 4, "col": 16},
    {"num": 35, "sym": "Br", "name": "Bromine", "row": 4, "col": 17},
    {"num": 36, "sym": "Kr", "name": "Krypton", "row": 4, "col": 18},
    {"num": 37, "sym": "Rb", "name": "Rubidium", "row": 5, "col": 1},
    {"num": 38, "sym": "Sr", "name": "Strontium", "row": 5, "col": 2},
    {"num": 39, "sym": "Y", "name": "Yttrium", "row": 5, "col": 3},
    {"num": 40, "sym": "Zr", "name": "Zirconium", "row": 5, "col": 4},
    {"num": 41, "sym": "Nb", "name": "Niobium", "row": 5, "col": 5},
    {"num": 42, "sym": "Mo", "name": "Molybdenum", "row": 5, "col": 6},
    {"num": 43, "sym": "Tc", "name": "Technetium", "row": 5, "col": 7},
    {"num": 44, "sym": "Ru", "name": "Ruthenium", "row": 5, "col": 8},
    {"num": 45, "sym": "Rh", "name": "Rhodium", "row": 5, "col": 9},
    {"num": 46, "sym": "Pd", "name": "Palladium", "row": 5, "col": 10},
    {"num": 47, "sym": "Ag", "name": "Silver", "row": 5, "col": 11},
    {"num": 48, "sym": "Cd", "name": "Cadmium", "row": 5, "col": 12},
    {"num": 49, "sym": "In", "name": "Indium", "row": 5, "col": 13},
    {"num": 50, "sym": "Sn", "name": "Tin", "row": 5, "col": 14},
    {"num": 51, "sym": "Sb", "name": "Antimony", "row": 5, "col": 15},
    {"num": 52, "sym": "Te", "name": "Tellurium", "row": 5, "col": 16},
    {"num": 53, "sym": "I", "name": "Iodine", "row": 5, "col": 17},
    {"num": 54, "sym": "Xe", "name": "Xenon", "row": 5, "col": 18},
    {"num": 55, "sym": "Cs", "name": "Caesium", "row": 6, "col": 1},
    {"num": 56, "sym": "Ba", "name": "Barium", "row": 6, "col": 2},
    {"num": 57, "sym": "La", "name": "Lanthanum", "row": 9, "col": 4},
    {"num": 58, "sym": "Ce", "name": "Cerium", "row": 9, "col": 5},
    {"num": 59, "sym": "Pr", "name": "Praseodymium", "row": 9, "col": 6},
    {"num": 60, "sym": "Nd", "name": "Neodymium", "row": 9, "col": 7},
    {"num": 61, "sym": "Pm", "name": "Promethium", "row": 9, "col": 8},
    {"num": 62, "sym": "Sm", "name": "Samarium", "row": 9, "col": 9},
    {"num": 63, "sym": "Eu", "name": "Europium", "row": 9, "col": 10},
    {"num": 64, "sym": "Gd", "name": "Gadolinium", "row": 9, "col": 11},
    {"num": 65, "sym": "Tb", "name": "Terbium", "row": 9, "col": 12},
    {"num": 66, "sym": "Dy", "name": "Dysprosium", "row": 9, "col": 13},
    {"num": 67, "sym": "Ho", "name": "Holmium", "row": 9, "col": 14},
    {"num": 68, "sym": "Er", "name": "Erbium", "row": 9, "col": 15},
    {"num": 69, "sym": "Tm", "name": "Thulium", "row": 9, "col": 16},
    {"num": 70, "sym": "Yb", "name": "Ytterbium", "row": 9, "col": 17},
    {"num": 71, "sym": "Lu", "name": "Lutetium", "row": 9, "col": 18},
    {"num": 72, "sym": "Hf", "name": "Hafnium", "row": 6, "col": 4},
    {"num": 73, "sym": "Ta", "name": "Tantalum", "row": 6, "col": 5},
    {"num": 74, "sym": "W", "name": "Tungsten", "row": 6, "col": 6},
    {"num": 75, "sym": "Re", "name": "Rhenium", "row": 6, "col": 7},
    {"num": 76, "sym": "Os", "name": "Osmium", "row": 6, "col": 8},
    {"num": 77, "sym": "Ir", "name": "Iridium", "row": 6, "col": 9},
    {"num": 78, "sym": "Pt", "name": "Platinum", "row": 6, "col": 10},
    {"num": 79, "sym": "Au", "name": "Gold", "row": 6, "col": 11},
    {"num": 80, "sym": "Hg", "name": "Mercury", "row": 6, "col": 12},
    {"num": 81, "sym": "Tl", "name": "Thallium", "row": 6, "col": 13},
    {"num": 82, "sym": "Pb", "name": "Lead", "row": 6, "col": 14},
    {"num": 83, "sym": "Bi", "name": "Bismuth", "row": 6, "col": 15},
    {"num": 84, "sym": "Po", "name": "Polonium", "row": 6, "col": 16},
    {"num": 85, "sym": "At", "name": "Astatine", "row": 6, "col": 17},
    {"num": 86, "sym": "Rn", "name": "Radon", "row": 6, "col": 18},
    {"num": 87, "sym": "Fr", "name": "Francium", "row": 7, "col": 1},
    {"num": 88, "sym": "Ra", "name": "Radium", "row": 7, "col": 2},
    {"num": 89, "sym": "Ac", "name": "Actinium", "row": 10, "col": 4},
    {"num": 90, "sym": "Th", "name": "Thorium", "row": 10, "col": 5},
    {"num": 91, "sym": "Pa", "name": "Protactinium", "row": 10, "col": 6},
    {"num": 92, "sym": "U", "name": "Uranium", "row": 10, "col": 7},
    {"num": 93, "sym": "Np", "name": "Neptunium", "row": 10, "col": 8},
    {"num": 94, "sym": "Pu", "name": "Plutonium", "row": 10, "col": 9},
    {"num": 95, "sym": "Am", "name": "Americium", "row": 10, "col": 10},
    {"num": 96, "sym": "Cm", "name": "Curium", "row": 10, "col": 11},
    {"num": 97, "sym": "Bk", "name": "Berkelium", "row": 10, "col": 12},
    {"num": 98, "sym": "Cf", "name": "Californium", "row": 10, "col": 13},
    {"num": 99, "sym": "Es", "name": "Einsteinium", "row": 10, "col": 14},
    {"num": 100, "sym": "Fm", "name": "Fermium", "row": 10, "col": 15},
    {"num": 101, "sym": "Md", "name": "Mendelevium", "row": 10, "col": 16},
    {"num": 102, "sym": "No", "name": "Nobelium", "row": 10, "col": 17},
    {"num": 103, "sym": "Lr", "name": "Lawrencium", "row": 10, "col": 18},
    {"num": 104, "sym": "Rf", "name": "Rutherfordium", "row": 7, "col": 4},
    {"num": 105, "sym": "Db", "name": "Dubnium", "row": 7, "col": 5},
    {"num": 106, "sym": "Sg", "name": "Seaborgium", "row": 7, "col": 6},
    {"num": 107, "sym": "Bh", "name": "Bohrium", "row": 7, "col": 7},
    {"num": 108, "sym": "Hs", "name": "Hassium", "row": 7, "col": 8},
    {"num": 109, "sym": "Mt", "name": "Meitnerium", "row": 7, "col": 9},
    {"num": 110, "sym": "Ds", "name": "Darmstadtium", "row": 7, "col": 10},
    {"num": 111, "sym": "Rg", "name": "Roentgenium", "row": 7, "col": 11},
    {"num": 112, "sym": "Cn", "name": "Copernicium", "row": 7, "col": 12},
    {"num": 113, "sym": "Nh", "name": "Nihonium", "row": 7, "col": 13},
    {"num": 114, "sym": "Fl", "name": "Flerovium", "row": 7, "col": 14},
    {"num": 115, "sym": "Mc", "name": "Moscovium", "row": 7, "col": 15},
    {"num": 116, "sym": "Lv", "name": "Livermorium", "row": 7, "col": 16},
    {"num": 117, "sym": "Ts", "name": "Tennessine", "row": 7, "col": 17},
    {"num": 118, "sym": "Og", "name": "Oganesson", "row": 7, "col": 18}
]

# Quick coordinates dictionary mapping (row, col) -> element
grid_map = {(el["row"], el["col"]): el for el in elements}

class SpeechEngine:
    """Robust text-to-speech player with immediate interruption support and voice selection."""
    def __init__(self):
        self.use_sapi = False
        self.use_pyttsx3 = False
        self.voice = None
        self.queue = queue.Queue()
        self.active = True
        self.engine = None
        self.voices = []
        self.current_voice_index = 0

        # First, try native Windows SAPI (extremely fast, zero latency, easily interruptible)
        try:
            import win32com.client
            self.voice = win32com.client.Dispatch("SAPI.SpVoice")
            self.use_sapi = True
            # Load SAPI voices
            sapi_voices = self.voice.GetVoices()
            self.voices = [v.GetDescription() for v in sapi_voices]
        except Exception:
            # Fall back to pyttsx3 in a background worker thread
            try:
                import pyttsx3
                self.use_pyttsx3 = True
                # Initialize engine once to get voices
                self.engine = pyttsx3.init()
                self.voices = [v.name for v in self.engine.getProperty('voices')]
                
                # Re-setup the background thread for the actual playback loop
                self.thread = threading.Thread(target=self._run_pyttsx3)
                self.thread.daemon = True
                self.thread.start()
            except Exception as e:
                print(f"Warning: Text-to-speech initialization failed ({e}). Running in silent mode.", file=sys.stderr)

    def _run_pyttsx3(self):
        import pyttsx3
        # The engine is already initialized in __init__
        while self.active:
            try:
                text = self.queue.get(timeout=0.1)
                if text is None:
                    break
                self.engine.say(text)
                self.engine.runAndWait()
            except queue.Empty:
                continue
            except Exception:
                pass

    def set_voice(self, index):
        """Sets the active voice by index."""
        self.current_voice_index = index
        if self.use_sapi and self.voice:
            try:
                self.voice.Voice = self.voice.GetVoices().Item(index)
            except Exception:
                pass
        elif self.use_pyttsx3 and self.engine:
            try:
                voices = self.engine.getProperty('voices')
                if index < len(voices):
                    self.engine.setProperty('voice', voices[index].id)
            except Exception:
                pass

    def preview_voice(self, index):
        """Temporarily sets the voice and speaks a preview phrase."""
        old_index = self.current_voice_index
        self.set_voice(index)
        self.speak("This is a voice")
        # We don't necessarily need to set it back immediately because 
        # the menu selection updates current_voice_index anyway.

    def speak(self, text):
        if self.use_sapi and self.voice:
            try:
                # Flag 3 = SVSFlagsAsync (1) + SVSFPurgeBeforeSpeak (2)
                self.voice.Speak(text, 3)
            except Exception:
                pass
        elif self.use_pyttsx3 and self.engine:
            # Clear speech queue
            while not self.queue.empty():
                try:
                    self.queue.get_nowait()
                except queue.Empty:
                    break
            try:
                self.engine.stop()
            except Exception:
                pass
            self.queue.put(text)
        else:
            # Print to standard error if TTS is not available
            pass

    def stop(self):
        self.active = False
        if self.use_sapi and self.voice:
            try:
                self.voice.Speak("", 3)
            except Exception:
                pass
        elif self.use_pyttsx3 and self.engine:
            try:
                self.engine.stop()
            except Exception:
                pass

def format_cell_content(num, sym):
    """Formats the atomic number and symbol to make a perfectly uniform 5-character cell content."""
    if num >= 100:
        return f"{num}{sym:<2s}"
    elif num >= 10:
        return f"{num} {sym:<2s}"[:5]
    else:
        return f" {num} {sym:<2s}"[:5]

def draw_table(current_element):
    """Draws the modern periodic table, highlighting the current element."""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("\033[1;36m" + "="*136 + "\033[0m")
    print(" \033[1;33;40mACCESSIBLE MODERN PERIODIC TABLE OF ELEMENTS\033[0m")
    print(" \033[37mInstructions: Use Arrow Keys (←, ↑, →, ↓) to explore. Press ESC to quit.\033[0m")
    print("\033[1;36m" + "="*136 + "\033[0m\n")

    # Column numbers header (1 to 18)
    col_header = "       " + "".join(f"  {c:<2d}  " for c in range(1, 19))
    print("\033[1;34m" + col_header + "\033[0m")

    # Render rows 1 to 10 (skipping 8 as visual separator)
    for r in range(1, 11):
        if r == 8:
            print() # Visual gap before Lanthanides/Actinides
            continue
        
        # Display row label
        row_prefix = f"Row {r:<2d} "
        sys.stdout.write("\033[1;34m" + row_prefix + "\033[0m")

        for c in range(1, 19):
            if (r, c) in grid_map:
                el = grid_map[(r, c)]
                content = format_cell_content(el["num"], el["sym"])
                cell_str = f"[{content}]"
                
                if el == current_element:
                    # Highlight selected element in bright green background with black text
                    sys.stdout.write(f"\033[1;30;102m{cell_str}\033[0m")
                else:
                    # Default colors: Colorize based on block series for extra beauty
                    # Lanthanides/Actinides (Rows 9 & 10): Purple
                    if r in [9, 10]:
                        sys.stdout.write(f"\033[35m{cell_str}\033[0m")
                    # Transition Metals: Blue-Grey
                    elif c >= 3 and c <= 12:
                        sys.stdout.write(f"\033[36m{cell_str}\033[0m")
                    # Noble Gases (Col 18): Yellow
                    elif c == 18:
                        sys.stdout.write(f"\033[33m{cell_str}\033[0m")
                    # Halogens & Non-metals: Green
                    elif c >= 13 and c <= 17:
                        sys.stdout.write(f"\033[32m{cell_str}\033[0m")
                    # Alkali & Alkaline Earth metals: Magenta
                    else:
                        sys.stdout.write(f"\033[95m{cell_str}\033[0m")
            else:
                # Empty cells
                sys.stdout.write("       ")
        sys.stdout.write("\n")

    # Legend & Information Panel
    print("\n" + "\033[1;36m" + "="*136 + "\033[0m")
    print(f" \033[1;30;102m SELECTED ELEMENT INFO \033[0m")
    print(f" \033[1;37mAtomic Number: \033[1;33m{current_element['num']}")
    print(f" \033[1;37mElement Name : \033[1;33m{current_element['name']}")
    print(f" \033[1;37mSymbol       : \033[1;33m{current_element['sym']} ({' '.join(current_element['sym'])})")
    
    # Format Period and Group text
    period = current_element['row'] if current_element['row'] <= 7 else (6 if current_element['row'] == 9 else 7)
    group = "Lanthanide (Visual Row 9)" if current_element['row'] == 9 else ("Actinide (Visual Row 10)" if current_element['row'] == 10 else current_element['col'])
    
    print(f" \033[1;37mPeriod       : \033[1;32m{period}   \033[1;37mGroup: \033[1;32m{group}")
    print("\033[1;36m" + "="*136 + "\033[0m")

def navigate(current_element, direction):
    """Computes the next element in the given direction using smart grid search."""
    curr_r, curr_c = current_element["row"], current_element["col"]

    if direction == "left":
        # Find elements in current row with col < current_col
        row_elements = [el for el in elements if el["row"] == curr_r and el["col"] < curr_c]
        if row_elements:
            # Pick the one closest to the left (highest column index)
            return max(row_elements, key=lambda x: x["col"])
        else:
            # Wrap to the previous row's rightmost element
            prev_rows = [el for el in elements if el["row"] < curr_r]
            # Skip visual gap separator (row 8)
            prev_rows = [el for el in prev_rows if el["row"] != 8]
            if prev_rows:
                target_r = max(prev_rows, key=lambda x: x["row"])["row"]
                row_elements = [el for el in elements if el["row"] == target_r]
                return max(row_elements, key=lambda x: x["col"])
            else:
                # Wraparound to the very last element in the table
                row_elements = [el for el in elements if el["row"] == 10]
                return max(row_elements, key=lambda x: x["col"])

    elif direction == "right":
        # Find elements in current row with col > current_col
        row_elements = [el for el in elements if el["row"] == curr_r and el["col"] > curr_c]
        if row_elements:
            # Pick the one closest to the right (lowest column index)
            return min(row_elements, key=lambda x: x["col"])
        else:
            # Wrap to the next row's leftmost element
            next_rows = [el for el in elements if el["row"] > curr_r]
            # Skip visual gap separator (row 8)
            next_rows = [el for el in next_rows if el["row"] != 8]
            if next_rows:
                target_r = min(next_rows, key=lambda x: x["row"])["row"]
                row_elements = [el for el in elements if el["row"] == target_r]
                return min(row_elements, key=lambda x: x["col"])
            else:
                # Wraparound to the very first element (Hydrogen)
                return grid_map[(1, 1)]

    elif direction == "down":
        # Find all rows below that have elements
        rows_below = [el["row"] for el in elements if el["row"] > curr_r and el["row"] != 8]
        if rows_below:
            target_r = min(rows_below)
            row_elements = [el for el in elements if el["row"] == target_r]
            # Pick the element in target row with the closest column alignment
            return min(row_elements, key=lambda x: abs(x["col"] - curr_c))
        else:
            return current_element # Stay if already at the bottom

    elif direction == "up":
        # Find all rows above that have elements
        rows_above = [el["row"] for el in elements if el["row"] < curr_r and el["row"] != 8]
        if rows_above:
            target_r = max(rows_above)
            row_elements = [el for el in elements if el["row"] == target_r]
            # Pick the element in target row with the closest column alignment
            return min(row_elements, key=lambda x: abs(x["col"] - curr_c))
        else:
            return current_element # Stay if already at the top

    return current_element

def get_period_group(el):
    """Returns the human-readable period and group for an element."""
    period = el['row'] if el['row'] <= 7 else (6 if el['row'] == 9 else 7)
    group = "Lanthanide" if el['row'] == 9 else ("Actinide" if el['row'] == 10 else str(el['col']))
    return period, group

def search_element(query):
    """Searches for an element by atomic number, symbol, or name."""
    query = query.strip().lower()
    if not query:
        return None
    
    # 1. Try atomic number
    try:
        num = int(query)
        for el in elements:
            if el["num"] == num:
                return el
    except ValueError:
        pass
    
    # 2. Try exact symbol (case-insensitive)
    for el in elements:
        if el["sym"].lower() == query:
            return el
            
    # 3. Try exact name (case-insensitive)
    for el in elements:
        if el["name"].lower() == query:
            return el
            
    # 4. Try partial name match
    for el in elements:
        if query in el["name"].lower():
            return el
            
    return None

def speak_element(speech, el, transition=None):


    """Speaks the element, optionally preceded by a transition message."""
    spaced_sym = ' '.join(el['sym'])
    element_text = f"{el['num']}. {el['name']} ({spaced_sym})"
    if transition:
        speech.speak(f"{transition}, {element_text}")
    else:
        speech.speak(element_text)

def voice_selection_menu(speech):
    """Displays a menu for selecting the TTS voice."""
    import keyboard
    
    voices = speech.voices
    if not voices:
        return
        
    selected_idx = 0
    # Preview the first voice immediately
    speech.preview_voice(selected_idx)
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\033[1;36m" + "="*60 + "\033[0m")
        print(" \033[1;33;40mVOICE SELECTION\033[0m")
        print(" \033[37mUse Arrow Keys (Up, Down) to browse, ENTER to select.\033[0m")
        print("\033[1;36m" + "="*60 + "\033[0m\n")
        
        for i, voice_name in enumerate(voices):
            if i == selected_idx:
                print(f" \033[1;30;102m> {voice_name}\033[0m")
            else:
                print(f"   {voice_name}")
        
        print("\n" + "\033[1;36m" + "="*60 + "\033[0m")
        
        event = keyboard.read_event()
        if event.event_type == keyboard.KEY_DOWN:
            if event.name == 'up':
                selected_idx = (selected_idx - 1) % len(voices)
                speech.preview_voice(selected_idx)
            elif event.name == 'down':
                selected_idx = (selected_idx + 1) % len(voices)
                speech.preview_voice(selected_idx)
            elif event.name == 'enter':
                speech.set_voice(selected_idx)
                return

def search_menu(speech, current_element):
    """Interactive search menu to find an element by name or atomic number."""
    import keyboard
    
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\033[1;36m" + "="*60 + "\033[0m")
    print(" \033[1;33;40mSEARCH ELEMENT\033[0m")
    print(" \033[37mSearch by name or atomic number. Press ENTER to search, ESC to cancel.\033[0m")
    print("\033[1;36m" + "="*60 + "\033[0m\n")
    
    query = ""
    sys.stdout.write(" Search: ")
    sys.stdout.flush()
    
    speech.speak("Type to search")
    
    while True:
        event = keyboard.read_event()
        if event.event_type == keyboard.KEY_DOWN:
            if event.name == 'esc':
                return current_element
            elif event.name == 'enter':
                sys.stdout.write("\n")
                break
            elif event.name == 'backspace':
                if query:
                    char_to_delete = query[-1]
                    query = query[:-1]
                    sys.stdout.write('\b \b')
                    sys.stdout.flush()
                    if char_to_delete.isupper():
                        speech.speak(f"cap {char_to_delete} deleted")
                    else:
                        speech.speak(f"{char_to_delete} deleted")
            elif len(event.name) == 1:
                char = event.name
                query += char
                sys.stdout.write(char)
                sys.stdout.flush()
                if char.isupper():
                    speech.speak(f"cap {char}")
                else:
                    speech.speak(char)

    if not query:
        return current_element

    # 1. Try search by atomic number (exact match)
    if query.isdigit():
        num = int(query)
        for el in elements:
            if el["num"] == num:
                return el

    # 2. Try search by symbol or name (exact match first, then partial)
    query_lower = query.lower()
    best_match = None
    
    for el in elements:
        name_lower = el["name"].lower()
        sym_lower = el["sym"].lower()
        
        if query_lower == name_lower or query_lower == sym_lower:
            return el
        
        if query_lower in name_lower or query_lower in sym_lower:
            if best_match is None or len(name_lower) < len(best_match["name"].lower()):
                best_match = el
                
    if best_match:
        return best_match

    # No match found
    speech.speak("No element found")
    time.sleep(1.0)
    return current_element

def main():
    import keyboard

    print("Initializing accessible periodic table...")
    speech = SpeechEngine()
    
    # Voice Selection Screen
    if speech.voices:
        voice_selection_menu(speech)
    
    # Start at Hydrogen (Row 1, Col 1)
    current_element = grid_map[(1, 1)]

    
    # Initial drawing and announcement
    draw_table(current_element)
    speak_element(speech, current_element)

    # Simple and robust keyboard loop
    while True:
        event = keyboard.read_event()
        if event.event_type == keyboard.KEY_DOWN:
            if event.name == 'esc':
                speech.speak("Goodbye")
                time.sleep(1.0)
                speech.stop()
                break
            elif event.name in ['left', 'right', 'up', 'down']:
                next_el = navigate(current_element, event.name)
                if next_el != current_element:
                    transition = None
                    if next_el["row"] != current_element["row"]:
                        row_num = next_el["row"]
                        if row_num == 9:
                            transition = "Moving to Lanthanides"
                        elif row_num == 10:
                            transition = "Moving to Actinides"
                        else:
                            transition = f"Moving to Period {row_num}"
                    
                    current_element = next_el
                    draw_table(current_element)
                    speak_element(speech, current_element, transition)
                else:
                    # Optional: play a subtle warning sound or announce edge
                    pass
            elif event.name == 'g':
                _, group = get_period_group(current_element)
                speech.speak(f"Group {group}")

            elif event.name == 'p':
                period, _ = get_period_group(current_element)
                speech.speak(f"Period {period}")
            elif event.name == 'z':
                speech.speak(f"Atomic number {current_element['num']}")
            elif event.name == '/':
                # Open search menu
                new_el = search_menu(speech, current_element)
                if new_el != current_element:
                    current_element = new_el
                    draw_table(current_element)
                    speak_element(speech, current_element, "Found")
                else:
                    # Just redraw if no change or cancelled
                    draw_table(current_element)

    # Clean up hooks
    try:
        keyboard.unhook_all()
    except Exception:
        pass

if __name__ == "__main__":
    main()
