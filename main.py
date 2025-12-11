# 11-mashq
words = ["apple", "banana", "orange", "kiwi", "ice"]
tuple(w for w in words if w[0].lower() in "aeiou")

# 12-mashq
tuple(i for i in range(1, 51) if str(i) == str(i)[0:])

# 13-mashq
s = "Hello"
tuple(ord(ch) for ch in s)

# 14-mashq
tuple(i**3 for i in range(1, 21) if i % 5 == 0)

# 15-mashq
words = ["python", "cat", "school", "sun", "apple"]
tuple(w for w in words if len(w) > 4)
