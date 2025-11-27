import time
import random

sentences = [
    "Python makes programming fun and simple.",
    "Practice regularly to improve your typing speed.",
    "Artificial Intelligence is transforming the world.",
    "Data science requires curiosity and patience."
]

def typing_test():
    print("\n----- Typing Speed Test -----")
    test_sentence = random.choice(sentences)
    print("\nType this sentence:")
    print(f"\n{test_sentence}")
    
    input("Press Enter when you're ready...")
    
    start_time = time.time()
    typed_sentence = input("\nStart typing here:\n")
    end_time = time.time()
    
    time_taken = end_time - start_time  # seconds
    words = len(typed_sentence.split())
    wpm = (words / time_taken) * 60
    
    # Accuracy calculation
    correct_chars = sum(1 for a, b in zip(test_sentence, typed_sentence) if a == b)
    accuracy = (correct_chars / len(test_sentence)) * 100
    
    print("\n----- Results -----")
    print(f"Time Taken: {time_taken:.2f} seconds")
    print(f"Words Per Minute (WPM): {wpm:.2f}")
    print(f"Accuracy: {accuracy:.2f}%")
    
typing_test()
