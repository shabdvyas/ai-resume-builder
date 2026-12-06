# ai-resume-builder

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

An interactive resume builder in pure Python. Answer a few questions and it generates a clean, professional resume in plain-text or Markdown format, with smart summary suggestions based on your target role and skills.

## Features

- Interactive question-based resume creation
- Auto-suggested professional summary for AI Engineer, Developer, Analyst and more
- Plain-text and Markdown output (`--md`)
- Save directly to a file with `--save`
- Sections: Summary, Skills, Experience/Projects, Education, Achievements
- Built-in `--demo` sample resume
- No external libraries required

## How to run

Requires Python 3.10 or newer.

```
git clone https://github.com/shabdvyas/ai-resume-builder.git
cd ai-resume-builder
python ai_resume_builder.py --demo
python ai_resume_builder.py --demo --md --save resume.md
python ai_resume_builder.py
```

## Example output

```
============================================================
SHABD VYAS
AI Engineer
============================================================
shabdvyas9@gmail.com | India | https://shabdvyas.in

SUMMARY
------------------------------------------------------------
AI Engineer skilled in Python, AI Agents, Machine Learning...
```

## Author

Shabd Vyas — AI Engineer

- Website: https://shabdvyas.in
- LinkedIn: https://www.linkedin.com/in/shabdvyas
