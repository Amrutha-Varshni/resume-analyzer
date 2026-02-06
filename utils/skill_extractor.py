def extract_skills(resume_text, skill_list):
    extracted = []
    for skill in skill_list:
        if skill.lower() in resume_text:
            extracted.append(skill)
    return list(set(extracted))
