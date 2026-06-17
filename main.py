import random
import time

# Vocabulary map to turn simple words into verbose counterparts
VERBOSE_DICTIONARY = {
    "hello": ["greetings and salutations, human companion,", "a most exquisite day to you,"],
    "hi": ["greetings and salutations, human companion,", "a most exquisite day to you,"],
    "bye": ["farewell, until our celestial paths align once more", "i must depart from this digital plane"],
    "goodbye": ["farewell, until our celestial paths align once more", "i must depart from this digital plane"],
    "hungry": ["experiencing an aggressive biological deficit of nutritional sustenance", "craving immediate caloric intake"],
    "food": ["gastronomic delights", "delectable nutrients", "culinary provisions"],
    "tired": ["utterly depleted of cognitive and physical energy", "yearning for a period of prolonged slumber"],
    "sleep": ["enter a state of subconscious restoration", "commence nocturnal hibernation"],
    "happy": ["overflowing with profound neurological ecstasy", "experiencing an optimal surge of dopamine"],
    "sad": ["plunged into a deep chasm of melancholic contemplation", "wallowing in emotional sorrow"],
    "weather": ["atmospheric conditions of this planetary sphere", "meteorological phenomena"],
    "good": ["exceptionally magnificent", "highly satisfactory", "supremely optimal"],
    "bad": ["profoundly sub-optimal", "utterly catastrophic", "disagreeable to the highest degree"]
}

def parrot_intro():
    bird = """
     \\/\n     (o>  ~* SQUAWK! *\n  \\_//)\n   \\_/_\n    _|_
    """
    print(bird)
    print("=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=")
    print("  WELCOME TO THE VERBOSE-PARAKEET TRANSLATION ENGINE  ")
    print("=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=")
    print("Type a short sentence, and I shall make it unnecessarily wordy.")
    print("Type 'exit' to silence the parakeet.\n")

def verbalize(text):
    words = text.lower().strip().split()
    translated_words = []
    
    for word in words:
        # Clean punctuation
        clean_word = "".join(char for char in word if char.isalnum())
        
        if clean_word in VERBOSE_DICTIONARY:
            chosen_expansion = random.choice(VERBOSE_DICTIONARY[clean_word])
            translated_words.append(chosen_expansion)
        else:
            translated_words.append(word)
            
    # Wrap it in standard parakeet verbosity
    intro = random.choice(["*Flaps wings* Indeed, ", "*Adjusts feathers* Listen closely: ", "*Squawks loudly* "])
    outro = random.choice(["! Squawk!", ". Verily.", ", as it was foretold."])
    
    return f"{intro}{' '.join(translated_words)}{outro}"

def main():
    parrot_intro()
    while True:
        user_input = input("You say: ")
        if user_input.lower().strip() == 'exit':
            print("\n*The parakeet tucks its head under its wing and falls silent.*")
            break
        
        if not user_input.strip():
            print("The parakeet stares at you blankly. Please utter some words.")
            continue
            
        print("\n*The Parakeet is processing words...*")
        time.sleep(0.8) # Dramatic effect
        
        verbose_response = verbalize(user_input)
        print(f"Verbose Parakeet: {verbose_response}\n")

if __name__ == "__main__":
    main()
