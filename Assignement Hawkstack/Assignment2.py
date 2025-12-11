from collections import Counter

def first_non_repeating_char(s):
    freq = Counter(s)
    for ch in s:
        if freq[ch] == 1:
            return ch
    return None

print(first_non_repeating_char("aabbcde")) 
print(first_non_repeating_char("aabb"))     
print(first_non_repeating_char(""))         
