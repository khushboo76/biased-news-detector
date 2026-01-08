CLICKBAIT_PATTERNS = [
    r"\b(?:you won't believe|shocking|mind[- ]?blowing|jaw[- ]?dropping|top \d+|what happens next"
    r"|secrets? (?:revealed|exposed)|unbelievable|insane|ultimate guide|everything you need to know"
    r"|this will change your life|literally|incredible|amazing|crazy|must see|epic|game[- ]?changer"
    r"|exclusive reveal"
    r"|breaking|breaking news|developing story|live updates|latest update|exclusive report"
    r"|major warning|official warning|experts warn|authorities warn|govt warns"
    r"|crisis deepens|chaos erupts|tensions rise|on high alert|state of emergency"
    r"|shocking report|new findings|new evidence|new study reveals|report reveals"
    r"|raises serious questions|sparks outrage|sparks controversy|criticized heavily"
    r"|what this means for you|here’s what you need to know|impact on citizens"
    r"|historic move|unprecedented|dramatic shift|major breakthrough|game-changing policy"
    r"|leaked documents|leaked report|leaked details|classified information"
    r"|political storm|faces backlash|faces scrutiny|under fire"
    r"|massive hike|price surge|economic slowdown|market crash|recession fears"
    r"|health alert|new symptoms|new variant|cases surge|infection spike"
    r"|fails to respond|refuses to comment|silent on issue"
    r"|public outcry|nation reacts|social media explodes|viral debate"
    r"|top officials involved|govt under pressure|key revelations"
    r"|threat level raised|security tightened|investigation launched"
    r"|deadly incident|fatal crash|massive explosion|disaster strikes"
    r"|major update expected|decision later today|announcement likely"
    r"|experts stunned|analysts shocked|unexpected twist"
    r")\b"
]


LOADED_LANGUAGE = [
    "outrage", "disaster", "corrupt", "traitor", "evil", "fake", "propaganda",
    "incompetent", "sham", "radical", "extremist", "toxic", "woke", "anti-national",
    "scandal", "illegitimate", "heroic", "glorious", "crisis", "unethical",
    "manipulative", "oppressive", "tyranny", "unlawful", "catastrophe", "threat",
    "outrageous", "betrayal", "controversial", "destructive", "fraud", "conspiracy",
    "exploit", "unprecedented",

    #negative/fear/anger
    "chaos", "collapse", "violent", "alarming", "disturbing", "threatening",
    "explosive", "shocking", "erupt", "turmoil", "backlash", "meltdown",
    "brutal", "devastating", "fail", "botched", "reckless", "disastrous",
    "abuse", "oppress", "targeted", "suppressed", "silenced", "smeared",
    "weaponized", "escalation", "aggression", "hostile", "blunder",
    "corruption", "cover-up", "rigged", "dictatorial", "fearmongering",
    "doomsday", "panic", "vulnerable", "collapse", "infamous"

    #positive/praise/glorification
    "remarkable", "extraordinary", "inspiring", "visionary", "revolutionary",
    "groundbreaking", "unbeatable", "unified", "prosperous", "trailblazing",
    "historic", "transformative", "resilient", "courageous", "legendary",
    "commendable", "unwavering", "paramount", "admirable"

    #political/ideological/trigger words
    "leftist", "right-wing", "ultra-left", "ultra-right", "hardline",
    "nationalist", "globalist", "elitist", "populist", "marxist", "capitalist",
    "authoritarian", "fascist", "communal", "polarizing", "divisive",
    "liberal agenda", "conservative agenda", "regime", "deep state"

    #Economical/Business/Sensational Words
    "market crash", "skyrocket", "plummet", "inflation-hit", "record-breaking",
    "unaffordable", "unsustainable", "crippling", "massive losses",
    "economic shock", "money-laundering", "tax evasion"

    #Crime Security Loaded Terms
    "notorious", "mastermind", "gang-operated", "terror-linked",
    "heinous", "barbaric", "massive crackdown", "underworld",
    "illegal syndicate", "security breach", "breached", "radicalized",
    "rogue", "lawless", "suspected", "alleged"

    #International/War Conflict Tone Setters
    "invasion", "seized", "occupied", "uprising", "civil unrest",
    "militarized", "strike back", "counter-offensive", "provocation",
    "ceasefire violation", "tensions rise", "hostilities renew"
]

HEDGE_WORDS = [
    "allegedly", "reportedly", "claims", "could", "might", "unconfirmed",
    "sources say", "possibly", "appears to", "seems", "tends to", "arguably",
    "potentially", "likely", "suggests",

    # vague attribution
    "as per sources", "according to sources", "top sources say",
    "as per reports", "according to police sources", "initial reports",
    "early reports", "as per officials", "unverified", "believed to be",
    "suspected", "hinted", "indicated", "speculated", "rumoured",
    "buzz is that", "word is that", "insiders say", "inputs suggest",
    "reports suggest", "media reports say", "circulating reports",
    "allegations", "apparently", "it is said that", "it is being said",
    "it is understood", "sources indicate", "suggestions are that",
    "highly placed sources", "sources claimed", "sources revealed",
    "sources hinted", "reports claimed", "reports alleged", "it appears",
    "it seems like",

    # --- Added Indian newsroom phrases ---
    "as per police", "police said", "police sources said",
    "according to senior officials", "according to eyewitnesses",
    "eyewitnesses say", "locals say", "locals claimed",
    "villagers say", "locals alleged",

    "inputs received", "intel suggests", "intelligence inputs say",
    "officials say", "officials claimed", "officials hinted",
    "official sources", "government sources say", "agency sources say",

    "reports have emerged", "reports indicate", "reports are coming in",
    "information received", "details awaited", "more details awaited",
    "probe underway", "investigation underway", "probe likely",
    "it is learnt", "it has emerged", "preliminary information",
    "preliminary probe suggests", "early indications", "initial findings",

    "according to unconfirmed reports", "as per initial investigation",
    "initial probe suggests", "preliminary reports say",
    "police are verifying", "verification underway",

    "sources within the party say", "party insiders say",
    "government insiders say", "bureaucratic sources say",
    "ministry sources say", "department sources say",

    "TV reports suggest", "TV channels reported",
    "media has learnt", "news has surfaced", "social media claims",
    "viral posts claim", "posts circulating online say",
    "internet is abuzz that",


    # more vague attribution
    "allegedly involved", "said to be", "thought to be",
    "believed to have", "unverified claims", "rumblings suggest",
    "circulating rumours", "grapevine says", "indications are that",
    "sources in the know say", "internal sources say",
    "sources familiar with the matter say",

    # political hedging
    "party sources", "political observers say",
    "analysts believe", "experts say", "experts suggest",
    "commentators say", "think tanks claim",

    # police/crime desk style
    "investigators suspect", "officers believe", "probe teams say",
    "CID sources say", "CBI sources say", "ED sources say",
    "NIA sources say",

    # TV debate / sensational lines
    "big claim", "major claim", "unverified footage",
    "viral but unverified", "viral yet unconfirmed",
    "what appears to be", "what seems like",
]


HYPERBOLE = [
    # Absolutes
    "always", "never", "everyone", "no one", "all", "none", "every", "nobody",
    "everything", "nothing", "entire", "complete", "total", "absolute",

    # Scale & magnitude 
    "massive", "huge", "giant", "mega", "historic", "unprecedented",
    "record[- ]?breaking", "largest[- ]?ever", "biggest[- ]?ever",
    "smallest[- ]?ever", "landmark", "watershed",

    # Sensational adjectives
    "shocking", "stunning", "explosive", "sensational", "dramatic",
    "jaw[- ]?dropping", "mind[- ]?blowing", "earth[- ]?shaking",
    "bombshell", "insane", "crazy", "wild",

    # Political / nationalistic hyperbole
    "anti[- ]?national", "nation[- ]?shaking", "threat[- ]?to[- ]?democracy",
    "betrayal[- ]?of[- ]?the[- ]?nation", "attack[- ]?on[- ]?India",
    "enemy[- ]?of[- ]?the[- ]?state", "national[- ]?interest",
    "patriotic", "anti[- ]?India",

    # Crisis framing
    "crisis", "emergency", "catastrophic", "disaster",
    "collapse", "meltdown", "chaos", "turmoil", "panic",
    "breaking[- ]?point",

    # Reform / change hype
    "game[- ]?changer", "revolutionary", "radical",
    "transformational", "life[- ]?changing",
    "historic[- ]?reform", "new[- ]?era", "turning[- ]?point",

    # Moral outrage / emotional pull
    "outrage", "furious", "angered", "slammed",
    "blasted", "lashed[- ]?out", "sparks[- ]?row",
    "political[- ]?storm",

    # Frequency exaggeration
    "everyday", "constantly", "non[- ]?stop", "again[- ]?and[- ]?again",
    "repeatedly",

    # TV debate / clickbait classics
    "truth[- ]?exposed", "reality[- ]?check", "full[- ]?story",
    "what[- ]?they[- ]?don’t[- ]?want[- ]?you[- ]?to[- ]?know",
    "exclusive", "big[- ]?reveal", "inside[- ]?story"
]

BIAS_LABELS = [
    "neutral",
    "opinionated",
    "sensational",
    "partisan-left",
    "partisan-right",
    "misleading",
    "fear-mongering",
    "propaganda"
]

