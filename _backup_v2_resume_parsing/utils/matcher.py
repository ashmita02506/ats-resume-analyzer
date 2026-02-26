import re

STOPWORDS = {
    "the", "is", "and", "to", "for", "with",
    "a", "an", "of", "in", "on", "at",
    "by", "from", "as", "that", "this"
}

def clean_text(text):
    text = text.lower()
    words = re.findall(r'\b[a-z]+\b', text)
    return {word for word in words if word not in STOPWORDS}

def calculate_ats_score(jd_text, resume_text):
    jd_keywords = clean_text(jd_text)
    resume_keywords = clean_text(resume_text)

    if len(jd_keywords) == 0:
        return 0

    matched_keywords = jd_keywords.intersection(resume_keywords)

    score = (len(matched_keywords) / len(jd_keywords)) * 100
    return round(score, 2)