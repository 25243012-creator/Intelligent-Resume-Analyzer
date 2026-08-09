TECHNICAL_SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "sql",
    "mysql",
    "data analysis",
    "data analytics",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "statistics",
    "excel",
    "power bi",
    "tableau",
    "data visualization",
    "html",
    "css",
    "javascript",
    "git",
    "github",
    "numpy",
    "pandas"
]


SOFT_SKILLS = [
    "communication",
    "teamwork",
    "leadership",
    "problem solving",
    "time management",
    "adaptability",
    "creativity",
    "critical thinking"
]


def find_skills(text, skill_list):

    text = text.lower()

    found = []

    for skill in skill_list:

        if skill in text:
            found.append(skill)

    return found


def analyze_resume(job_description, resume):

    # Find technical skills required by the JD
    required_technical = find_skills(
        job_description,
        TECHNICAL_SKILLS
    )

    # Find technical skills present in resume
    resume_technical = find_skills(
        resume,
        TECHNICAL_SKILLS
    )

    # Find soft skills required by JD
    required_soft = find_skills(
        job_description,
        SOFT_SKILLS
    )

    # Find soft skills present in resume
    resume_soft = find_skills(
        resume,
        SOFT_SKILLS
    )


    # Matched technical skills
    matched_technical = [
        skill
        for skill in required_technical
        if skill in resume_technical
    ]


    # Missing technical skills
    missing_technical = [
        skill
        for skill in required_technical
        if skill not in resume_technical
    ]


    # Matched soft skills
    matched_soft = [
        skill
        for skill in required_soft
        if skill in resume_soft
    ]


    # Missing soft skills
    missing_soft = [
        skill
        for skill in required_soft
        if skill not in resume_soft
    ]


    # Technical score
    if len(required_technical) > 0:

        technical_score = (
            len(matched_technical)
            / len(required_technical)
        ) * 100

    else:

        technical_score = 0


    # Soft skill score
    if len(required_soft) > 0:

        soft_score = (
            len(matched_soft)
            / len(required_soft)
        ) * 100

    else:

        soft_score = 0


    # Overall score
    total_required = (
        len(required_technical)
        + len(required_soft)
    )

    total_matched = (
        len(matched_technical)
        + len(matched_soft)
    )


    if total_required > 0:

        overall_score = (
            total_matched
            / total_required
        ) * 100

    else:

        overall_score = 0


    return {

        "technical_score":
            round(technical_score, 2),

        "soft_score":
            round(soft_score, 2),

        "overall_score":
            round(overall_score, 2),

        "matched_technical":
            matched_technical,

        "missing_technical":
            missing_technical,

        "matched_soft":
            matched_soft,

        "missing_soft":
            missing_soft
    }
