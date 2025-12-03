import regex

def count_matches(patterns, text):
    total, spans = 0, []
    for p in patterns:
        for m in regex.finditer(p, text, flags=regex.I):
            total += 1
            spans.append((m.start(), m.end()))
    return total, spans

def count_keywords(keywords, text):
    tokens = regex.findall(r"\p{L}+", text.lower())
    hits = [tok for tok in tokens if tok in set(map(str.lower, keywords))]
    return len(hits), hits
