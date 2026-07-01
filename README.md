**Version:** 1.0.0

**Status:** Active Development

**Current Module:** TryHackMe Data Collection

**Engineering Standard:** Randall Tillman Engineering Repository Standard v1.0


# Career Intelligence Platform

### Know What You've Learned. Show What You've Built.

---

# Executive Summary

Career Intelligence Platform is an automation platform designed to inventory, organize, and analyze technical experience across cybersecurity training, cloud projects, certifications, and software development.

Technical professionals spend years building knowledge through labs, certifications, GitHub projects, and real-world engineering. Unfortunately, that knowledge becomes scattered across multiple platforms and is difficult to communicate effectively during resume updates, interviews, and career planning.

Career Intelligence Platform was created to solve that problem.

The platform continuously collects technical accomplishments, organizes them into structured data, identifies knowledge gaps, and ultimately assists with resume generation, portfolio management, interview preparation, and career development.

The current release focuses on automating the collection of completed TryHackMe training rooms. Future releases will expand to GitHub, AWS, certifications, badges, resumes, and intelligent job matching.

---

# Problem Statement

Technical professionals continuously develop new skills.

Unfortunately, those accomplishments become fragmented across:

- Training platforms
- GitHub repositories
- Cloud projects
- Certifications
- Technical documentation
- Personal notes
- Professional experience

As careers evolve, answering simple questions becomes surprisingly difficult.

- What have I actually learned?
- Which projects best support this job?
- Which technologies have I used?
- What cybersecurity tools have I worked with?
- Where are my skill gaps?
- What should I study next?

Updating resumes often becomes a manual, time-consuming process that relies on memory instead of data.

Career Intelligence Platform automates that process.

---

# Business Value

Career Intelligence Platform provides a centralized engineering inventory that enables professionals to:

- Automatically inventory technical skills
- Reduce resume preparation time
- Improve job matching
- Track certifications and completed training
- Identify knowledge gaps
- Support interview preparation
- Organize technical accomplishments
- Continuously document engineering growth

---

# Current Capabilities (Version 1)

The first module automates the collection of completed TryHackMe rooms.

Current features include:

- Automated browser interaction using Selenium
- Chromium browser automation
- Dynamic page parsing
- Pagination support
- Duplicate detection
- Structured CSV export
- Difficulty level collection
- Room URL collection
- Inventory of 125 completed cybersecurity labs

---

# System Architecture

```
Python
      │
      ▼
 Selenium
      │
      ▼
 ChromeDriver
      │
      ▼
 Chromium Browser
      │
      ▼
 TryHackMe
      │
      ▼
 Structured CSV Dataset
```

---

# Technologies

- Python
- Selenium
- Chromium
- ChromeDriver
- CSV
- HTML
- CSS Selectors
- Browser Automation

---

# Engineering Challenges

## Challenge 1 — Browser Automation Failed

### Symptoms

Browser automation repeatedly failed when using Firefox.

### Investigation

- Verified Selenium installation
- Verified GeckoDriver configuration
- Compared Firefox and Chromium behavior
- Investigated Linux browser permissions

### Root Cause

Firefox installed through Snap introduced sandbox restrictions that interfered with reliable WebDriver control.

### Resolution

Migrated browser automation to Chromium with ChromeDriver.

### Lesson Learned

Development environments are part of the software architecture. Browser packaging and operating system security can directly affect automation reliability.

---

## Challenge 2 — Incorrect Room Collection

### Symptoms

The scraper collected only a small number of rooms instead of the complete training history.

### Investigation

- Reviewed generated HTML
- Inspected CSS selectors
- Compared visible and hidden elements
- Validated extracted data

### Root Cause

The original CSS selector captured unrelated room cards instead of only completed rooms.

### Resolution

Refined the selectors to target only visible completed room cards.

### Lesson Learned

Reliable automation depends on understanding the structure of the Document Object Model (DOM), not simply locating text on the page.

---

## Challenge 3 — Pagination

### Symptoms

Only the first page of completed rooms was collected.

### Investigation

- Examined pagination controls
- Reviewed page behavior
- Tested navigation methods

### Root Cause

Training history spans multiple dynamically generated pages.

### Resolution

Implemented repeatable page navigation and duplicate detection.

### Lesson Learned

Many automation problems are workflow problems rather than programming problems.

---

## Challenge 4 — Project Evolution

### Symptoms

The original project scope quickly expanded beyond a simple TryHackMe scraper.

### Investigation

Reviewed additional career development needs including GitHub projects, certifications, resumes, interview preparation, and skill analysis.

### Root Cause

The real problem was not collecting TryHackMe rooms—it was organizing an entire technical career.

### Resolution

Expanded the design into the Career Intelligence Platform.

### Lesson Learned

Sometimes solving one small problem exposes a much larger opportunity.

---

# Lessons Learned

Building Career Intelligence Platform reinforced several engineering principles:

- Solve real problems first.
- Build reusable automation.
- Validate assumptions with data.
- Design for future growth.
- Document engineering decisions.
- Treat debugging as investigation, not trial and error.

---

# Roadmap

## Version 2

- TryHackMe Badge Collection

## Version 3

- GitHub Repository Inventory

## Version 4

- Resume Skill Extraction

## Version 5

- Job Description Analysis

## Version 6

- Skill Gap Analysis

## Version 7

- Interview Preparation

## Version 8

- AI-Powered Career Advisor

---

# Repository Structure

```
career-intelligence-platform/

README.md
requirements.txt
.gitignore

src/
data/
docs/
images/
tests/
```

---

# Status

**Current Version:** 1.0

Development Status:

Active Development

---

## Author

**Randall Tillman**

Cloud Security Engineer • AI Security • AWS • Terraform • Python • Automation

Building secure cloud applications while documenting the engineering journey.
