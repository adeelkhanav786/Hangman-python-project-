import random
from words import words_list  # calling words_list from words.py file (a list of words)
def get_valid_word(words): 
    word = random.choice(words)  # randomly choose a word from the list
    return word.upper()  # return the word in uppercase

def display_hangman(tries):
    raise NotImplementedError # Placeholder for the hangman display function

 
def play(word):
    word_completion = "_" * len(word)  # string of underscores representing unguessed letters,the length of the word  = the no of letters in the word
    guessed = False  # flag to indicate if the word has been guessed
    guessed_letters = []  # list to keep track of guessed letters
    guessed_words = []  # list to keep track of guessed words
    tries = 6 # number of tries the player has
    print("🎯Let's play Hangman!")
    print(display_hangman(tries))   # display the initial hangman state 
    print(word_completion)
    print("\n")
    while not guessed and tries > 0:     # using a while loop to continue the game until the word is guessed or tries run out
        guess = input("Please guess a letter or word: ").upper()

        if len(guess) == 1 and guess.isalpha():    # check if the guess is a single letter

            if guess in guessed_letters:
                print("📢 You already guessed the letter", guess)      # check if the letter is already guessed in guessed_letters list

            elif guess not in word:    # check if the guessed letter is not in the word

                print(guess, "❌is not in the word.") 
                tries -= 1    # decrement the number of tries

                guessed_letters.append(guess) # add the guessed letter to the list of guessed letters

            else:
                print(" ✅ Good job,", guess, "is in the word!")  # if the guessed letter is in the word
                guessed_letters.append(guess)
                word_as_list = list(word_completion) # convert the word_completion string to a list to manipulate 

                indices = [i for i, letter in enumerate(word) if letter == guess] # find all indices of the guessed letter in the word
                for index in indices:
                    word_as_list[index] = guess # replace the underscores with the guessed letter at the correct indices

                word_completion = "".join(word_as_list) # convert the list back to a string

                if "_" not in word_completion: # check if there are no more underscores in word_completion
                    guessed = True
        elif len(guess) == len(word) and guess.isalpha():  # check if the guess is a word with the same length as the target word
            if guess in guessed_words: # check if the word has already been guessed
                print("📢 You already guessed the word", guess) 
            elif guess != word: # check if the guessed word is not the target word
                print(guess, " ❌is not the word.")
                tries -= 1
                guessed_words.append(guess)
            else: # if the guessed word is correct
                guessed = True
                word_completion = word # reveal the word
        else:
            print(" 😬 Not a valid guess.")
        print(display_hangman(tries))
        print(word_completion)
        print("\n")
    if guessed:
        print(" 😊🎊🎉 Congrats, you guessed the word! You win!")  
    else:
        print(" ☠️☠️☠️ Sorry, you ran out of tries. The word was " + word + ". Maybe next time!") # reveal the word if the player runs out of tries

def display_hangman(tries): # function to display the hangman state based on the number of tries left


    stages = [  # final state: head, torso, both arms, and both legs
                """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / \\
                   -
                """,
                # head, torso, both arms, and one leg
                """
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |    //
                   -
                """,
                # head, torso, and both arms
                """
                   --------
                   |      |
                   |      O
                   |     \\|//
                   |      |
                   |      
                   -
                """,
                # head, torso, and one arm
                """
                   --------
                   |      |
                   |      O
                   |     \\|
                   |      |
                   |     
                   -
                """,
                # head and torso
                """
                   --------
                   |      |
                   |      O
                   |      |
                   |      |
                   |     
                   -
                """,
                # head only
                """
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |     
                   -
                """,
                # initial empty state
                """
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |     
                   -
           """
    ]
    return stages[tries]
def main():
    word = get_valid_word(words_list) # get a random valid word from the list
    play(word)    # Main function to start the game
    while input("Play Again? (Y/N) ").upper() == "Y": # ask the player if they want to play again
        word = get_valid_word(words_list)
        play(word)

if __name__ == "__main__": # if the script is run directly, call the main function(runs in vs code or terminal)
    main()

