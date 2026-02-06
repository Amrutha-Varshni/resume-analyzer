def calculate_scores(matched_skills, required_skills):
    skill_confidence = {}
    
    for skill in required_skills:
        skill_confidence[skill] = 100 if skill in matched_skills else 0

    role_readiness = int((len(matched_skills) / len(required_skills)) * 100)

    resume_strength = (
        role_readiness * 0.7 +
        (len(matched_skills) * 5)
    )

    return skill_confidence, role_readiness, int(resume_strength)
