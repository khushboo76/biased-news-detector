import regex
import re

def readability_flesch(text):
    sentences = max(1, len(re.split(r"[.!?]+", text)))
    words = regex.findall(r"\p{L}+", text)
    syllables = sum(len(re.findall(r"[aeiouy]+", w.lower())) for w in words)
    W = max(1, len(words))
    S = sentences
    score = 206.835 - 1.015 * (W / S) - 84.6 * (syllables / W)
    return max(-50, min(120, score))
