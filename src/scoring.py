from .patterns import CLICKBAIT_PATTERNS, LOADED_LANGUAGE, HEDGE_WORDS, HYPERBOLE, BIAS_LABELS
from utils.text_utils import count_matches, count_keywords
from utils.readability import readability_flesch

def compute_bias(text, zshot, sent):

    z_res = zshot(text[:512], BIAS_LABELS, multi_label=False)
    label = z_res["labels"][0]
    conf = z_res["scores"][0]

    sent_res = sent(text[:512])[0]
    sentiment_label = sent_res["label"]
    sentiment_strength = sent_res["score"]

    cb_count, _ = count_matches(CLICKBAIT_PATTERNS, text)
    ll_count, ll_hits = count_keywords(LOADED_LANGUAGE, text)
    hh_count, hh_hits = count_keywords(HEDGE_WORDS + HYPERBOLE, text)

    readability = readability_flesch(text)

    weights = {"neutral/objective": 10, "opinionated": 65,
               "sensational": 80, "partisan-left": 75, "partisan-right": 75}

    z = weights.get(label, 60) * (0.5 + 0.5*conf) * 0.5
    s = (sentiment_strength*100) * 0.15
    cb = min(100, cb_count*40) * 0.15
    ll = min(100, ll_count*10) * 0.10
    hh = min(100, hh_count*8) * 0.05
    r = max(0, 60 - readability) * 0.05

    score = min(100.0, round(z+s+cb+ll+hh+r,1))

    return {
        "score": score,
        "stance": label,
        "stance_conf": round(conf, 3),
        "sentiment": sentiment_label.capitalize(),
        "sentiment_strength": round(sentiment_strength, 3),
        "clickbait_count": cb_count,
        "loaded_words": ll_hits,
        "hedge_hyperbole": hh_hits,
        "readability": round(readability, 1)
    }
