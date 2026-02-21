import os
import pickle

# Read the input text file
with open('input.txt', 'r', encoding='utf-8') as f:
    data = f.read()

print(f"Total characters: {len(data)}")

# Get unique characters
chars = sorted(list(set(data)))
vocab_size = len(chars)
print(f"Vocab size: {vocab_size}")

# Create character mappings
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for i, ch in enumerate(chars)}

# Encode the data
def encode(s):
    return [stoi[c] for c in s]

def decode(l):
    return ''.join([itos[i] for i in l])

# Encode all data
data_encoded = encode(data)

# Split into train/val (90/10)
n = len(data_encoded)
train_data = data_encoded[:int(n * 0.9)]
val_data = data_encoded[int(n * 0.9):]

# Save as binary files
with open('train.bin', 'wb') as f:
    pickle.dump(train_data, f)

with open('val.bin', 'wb') as f:
    pickle.dump(val_data, f)

print("Data preparation complete!")
print(f"Train samples: {len(train_data)}, Val samples: {len(val_data)}")