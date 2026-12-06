#!/usr/bin/env python3
"""
AI Resume Builder
-----------------
An interactive resume builder in pure Python. Answer a few questions and it
generates a clean, professional resume in plain text and Markdown formats.
Includes smart summary suggestions based on your role and skills, and a
built-in demo so you can see the output instantly.

Usage:
    python ai_resume_builder.py            # interactive mode
    python ai_resume_builder.py --demo     # generate a sample resume
    python ai_resume_builder.py --demo --md  # sample resume in Markdown
"""

import argparse

ROLE_SUMMARIES = {
    "ai engineer": "AI Engineer skilled in {skills}. Passionate about building practical AI tools and agents that solve real-world problems.",
    "software developer": "Software Developer with strong experience in {skills}. Focused on writing clean, efficient and well-tested code.",
    "data analyst": "Data Analyst experienced in {skills}. Skilled at turning raw data into clear insights and decisions.",
    "web developer": "Web Developer specialised in {skills}. Builds fast, responsive and user-friendly websites.",
    "student": "Motivated student skilled in {skills}. Eager to learn, build projects and grow as a professional.",
}
DEFAULT_SUMMARY = "Professional skilled in {skills}. Dedicated to quality work, continuous learning and measurable results."


def suggest_summary(role, skills):
    template = ROLE_SUMMARIES.get(role.strip().lower(), DEFAULT_SUMMARY)
    skill_text = ", ".join(skills[:4]) if skills else "problem solving"
    return template.format(skills=skill_text)


def build_text(data):
    lines = []
    lines.append("=" * 60)
    lines.append(data["name"].upper())
    lines.append(data["role"])
    lines.append("=" * 60)
    contact = " | ".join(x for x in [data["email"], data["phone"], data["location"], data["website"]] if x)
    if contact:
        lines.append(contact)
    lines.append("")
    lines.append("SUMMARY")
    lines.append("-" * 60)
    lines.append(data["summary"])
    lines.append("")
    if data["skills"]:
        lines.append("SKILLS")
        lines.append("-" * 60)
        for s in data["skills"]:
            lines.append(f"  - {s}")
        lines.append("")
    if data["experience"]:
        lines.append("EXPERIENCE / PROJECTS")
        lines.append("-" * 60)
        for title, org, period, desc in data["experience"]:
            lines.append(f"{title} — {org} ({period})")
            if desc:
                lines.append(f"  {desc}")
        lines.append("")
    if data["education"]:
        lines.append("EDUCATION")
        lines.append("-" * 60)
        for edu in data["education"]:
            lines.append(f"  - {edu}")
        lines.append("")
    if data["achievements"]:
        lines.append("ACHIEVEMENTS")
        lines.append("-" * 60)
        for a in data["achievements"]:
            lines.append(f"  - {a}")
        lines.append("")
    return "\n".join(lines)


def build_markdown(data):
    lines = [f"# {data['name']}", f"**{data['role']}**", ""]
    contact = " | ".join(x for x in [data["email"], data["phone"], data["location"], data["website"]] if x)
    if contact:
        lines += [contact, ""]
    lines += ["## Summary", data["summary"], ""]
    if data["skills"]:
        lines += ["## Skills"] + [f"- {s}" for s in data["skills"]] + [""]
    if data["experience"]:
        lines += ["## Experience / Projects"]
        for title, org, period, desc in data["experience"]:
            lines.append(f"### {title} — {org} ({period})")
            if desc:
                lines.append(desc)
        lines.append("")
    if data["education"]:
        lines += ["## Education"] + [f"- {e}" for e in data["education"]] + [""]
    if data["achievements"]:
        lines += ["## Achievements"] + [f"- {a}" for a in data["achievements"]] + [""]
    return "\n".join(lines)


def ask(prompt, default=""):
    value = input(prompt).strip()
    return value or default


def interactive():
    print("AI RESUME BUILDER — answer the questions (Enter to skip)\n")
    data = {}
    data["name"] = ask("Full name: ", "Your Name")
    data["role"] = ask("Target role (e.g. AI Engineer): ", "Professional")
    data["email"] = ask("Email: ")
    data["phone"] = ask("Phone: ")
    data["location"] = ask("Location: ")
    data["website"] = ask("Website/GitHub: ")
    skills = ask("Skills (comma separated): ")
    data["skills"] = [s.strip() for s in skills.split(",") if s.strip()]
    suggested = suggest_summary(data["role"], data["skills"])
    print(f"\nSuggested summary:\n{suggested}")
    custom = ask("Press Enter to use it, or type your own summary: ")
    data["summary"] = custom or suggested
    data["experience"] = []
    while True:
        title = ask("\nExperience/Project title (Enter to finish): ")
        if not title:
            break
        org = ask("Organisation: ")
        period = ask("Period (e.g. 2025 - Present): ")
        desc = ask("One-line description: ")
        data["experience"].append((title, org, period, desc))
    edu = ask("\nEducation (comma separated): ")
    data["education"] = [e.strip() for e in edu.split(",") if e.strip()]
    ach = ask("Achievements (comma separated): ")
    data["achievements"] = [a.strip() for a in ach.split(",") if a.strip()]
    return data


DEMO = {
    "name": "Shabd Vyas",
    "role": "AI Engineer",
    "email": "shabdvyas9@gmail.com",
    "phone": "",
    "location": "India",
    "website": "https://shabdvyas.in",
    "skills": ["Python", "AI Agents", "Machine Learning", "Web Development", "Animation"],
    "summary": "",
    "experience": [
        ("Founder", "Shin Craft Motion", "2026 - Present", "Builds animated scroll-based websites for clients."),
        ("AI Projects", "GitHub (shabdvyas)", "2026 - Present", "90+ open-source Python AI tools and agents."),
    ],
    "education": ["Grade 10, New Look School, Sagwara"],
    "achievements": ["Grand Prize Winner — Times of India AI Bootcamp (International Rank 1)"],
}


def main():
    parser = argparse.ArgumentParser(description="Interactive resume builder in pure Python")
    parser.add_argument("--demo", action="store_true", help="generate a sample resume")
    parser.add_argument("--md", action="store_true", help="output in Markdown")
    parser.add_argument("--save", metavar="FILE", help="save resume to a file")
    args = parser.parse_args()

    if args.demo:
        data = dict(DEMO)
        data["summary"] = suggest_summary(data["role"], data["skills"])
    else:
        data = interactive()

    output = build_markdown(data) if args.md else build_text(data)
    print("\n" + output)
    if args.save:
        with open(args.save, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Saved to {args.save}")


if __name__ == "__main__":
    main()
