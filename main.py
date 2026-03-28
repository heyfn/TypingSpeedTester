import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.", 
    "She sells seashells by the seashore.",
    "How much wood would a woodchuck chuck if a woodchuck could chuck wood?",
    "I scream, you scream, we all scream for ice cream.",
    "To be or not to be, that is the question."
]

def measure_accuracy(user_input, test_sentence):
    user_words = user_input.split()
    test_words = test_sentence.split()
    correct_words = sum(1 for u, t in zip(user_words, test_words) if u == t)
    total_words = len(test_words)
    accuracy = (correct_words / total_words) * 100
    return accuracy

def typing_test():
    test_sentence = random.choice(sentences)
    print("Type the following sentence as fast as you can:")
    print(test_sentence)
    input("Press Enter to start...")
    start_time = time.time()# Record the start time
    user_input = input("Start typing: \n")
    end_time = time.time()# Record the end time
    time_taken = end_time - start_time
    if user_input == test_sentence:
        print(f"Congratulations! You typed the sentence correctly in {time_taken:.2f} seconds.")
    else:
        print(f"Oops! The correct sentence was: '{test_sentence}'")
        print(f"You took {time_taken:.2f} seconds, but your input was incorrect.")
    words_typed = len(test_sentence.split())  
    print("RESULTS:")
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words typed: {words_typed}")
    print(f"Typing speed: {words_typed / time_taken:.2f} words per second")
    print(f"Accuracy: {measure_accuracy(user_input, test_sentence):.2f}%")

typing_test()    