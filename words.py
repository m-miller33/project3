import numpy as np

def num_letters(num_rows, num_columns):
    return num_rows * num_columns

assert num_letters(3, 4) == 12
assert num_letters(13, 4) == 52
assert num_letters(4, 4) == 16
assert num_letters(6, 4) == 24
assert num_letters(6, 7) == 42
print("checking assertions.")

filename = "loop4.csv"

data = np.loadtxt("loop4.csv", delimiter = ",", dtype = str, encoding = 'utf8')
words = []

rows, columns = data.shape

for r in range(rows):
    for c in range(columns):
        words.append(data[r, c])

assert len(words) == num_letters(rows, columns)
print("Count: ", len(words))

words = []

for r in range(rows):
    for c in range(columns - 1):
        word = data[r, c] + data[r, c +1]
        words.append(word)

print(words)


        
    

        
    
