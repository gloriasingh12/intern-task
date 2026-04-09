# =================================================================
# PROJECT: Text Generation Model
# DESCRIPTION: A Markov Chain-based model to generate coherent text.
# DELIVERABLE: A Python script demonstrating text generation logic.
# =================================================================

import random

class TextGenerator:
    def __init__(self):
        self.model = {}

    def train(self, text):
        """Builds a frequency dictionary of word pairs."""
        words = text.split()
        for i in range(len(words) - 1):
            current_word = words[i]
            next_word = words[i + 1]
            if current_word not in self.model:
                self.model[current_word] = []
            self.model[current_word].append(next_word)

    def generate(self, start_word, length=30):
        """Generates a paragraph starting from a specific word."""
        if start_word not in self.model:
            return "Start word not found in training data."
        
        current_word = start_word
        result = [current_word]
        
        for _ in range(length):
            if current_word in self.model:
                next_word = random.choice(self.model[current_word])
                result.append(next_word)
                current_word = next_word
            else:
                break
        
        return " ".join(result) + "."

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # Training Data: A sample text on a specific topic (AI)
    training_data = """
    Artificial Intelligence is the future of modern technology. 
    Technology is changing the way we interact with machines and data. 
    Machines are becoming smarter every day through deep learning. 
    Learning from data is the core of any text generation model. 
    Modern AI can generate coherent paragraphs on specific topics easily.
    """
    
    # Initialize and Train the model
    gen = TextGenerator()
    gen.train(training_data)
    
    print("TASK 4: TEXT GENERATION MODEL")
    print("-" * 35)
    
    # Generate text based on a user prompt (start_word)
    prompt = "Artificial"
    generated_text = gen.generate(prompt, length=20)
    
    print(f"PROMPT: {prompt}")
    print(f"GENERATED TEXT: {generated_text}")
    print("-" * 35)
    print("NOTE: This model uses a Markov Chain logic to predict the next word.")
