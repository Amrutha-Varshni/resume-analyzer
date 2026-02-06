def match_skills(resume_skills, required_skills):
    matched = list(set(resume_skills) & set(required_skills))
    missing = list(set(required_skills) - set(resume_skills))
    return matched, missing
