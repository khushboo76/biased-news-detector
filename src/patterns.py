CLICKBAIT_PATTERNS = [
    r"\b(?:you won't believe|shocking|mind[- ]?blowing|jaw[- ]?dropping|top \d+|what happens next"
    r"|secrets? (?:revealed|exposed)|unbelievable|insane|ultimate guide|everything you need to know"
    r"|this will change your life|literally|incredible|amazing|crazy|must see|epic|game[- ]?changer"
    r"|exclusive reveal)\b"
]

LOADED_LANGUAGE = [
    "outrage", "disaster", "corrupt", "traitor", "evil", "fake", "propaganda",
    "incompetent", "sham", "radical", "extremist", "toxic", "woke", "anti-national",
    "scandal", "illegitimate", "heroic", "glorious", "crisis", "unethical",
    "manipulative", "oppressive", "tyranny", "unlawful", "catastrophe", "threat",
    "outrageous", "betrayal", "controversial", "destructive", "fraud", "conspiracy",
    "exploit", "unprecedented"
]

HEDGE_WORDS = [
    "allegedly", "reportedly", "claims", "could", "might", "unconfirmed", "sources say",
    "possibly", "appears to", "seems", "tends to", "arguably", "potentially", "likely", "suggests"
]

HYPERBOLE = [
    "always", "never", "everyone", "no one", "all", "none", "every", "nobody",
    "everything", "unprecedented", "once-in-a-lifetime", "revolutionary", "massive",
    "dramatic", "extreme", "radical", "game[- ]?changer", "mind[- ]?blowing", "insane",
    "life[- ]?changing", "staggering", "catastrophic", "legendary", "ultimate"
]

BIAS_LABELS = ["neutral/objective", "opinionated", "sensational", "partisan-left", "partisan-right"]
