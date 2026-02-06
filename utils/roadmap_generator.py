def generate_roadmap(missing_skills):
    roadmap = []
    day = 1

    for skill in missing_skills:
        roadmap.append(f"Day {day}-{day+2}: Learn basics of {skill}")
        day += 3

    return roadmap
