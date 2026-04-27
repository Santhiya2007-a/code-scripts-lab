def length_of_last_word(s):
    words = s.strip().split()
    return len(words[-1])

s = "Welcome to DevOps Learning"
length = length_of_last_word(s)
print("Length of last word:", length)