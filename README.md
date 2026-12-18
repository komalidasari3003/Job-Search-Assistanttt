# JobSeeker AI

<p align="center">
  <strong>Your AI-powered career companion for managing job applications, analyzing resumes, discovering opportunities, and simplifying your job search.</strong>
</p>

<p align="center">
  <a href="https://github.com/komalidasari3003/Job-Search-Assistanttt">GitHub Repository</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#ai-assistant">AI Assistant</a> ·
  <a href="#mcp-server-and-ai-agent-integration">MCP Integration</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-JobSeeker%20AI-blue" alt="JobSeeker AI">
  <img src="https://img.shields.io/badge/AI%20Powered-Yes-purple" alt="AI Powered">
  <img src="https://img.shields.io/badge/Self--Hosted-Docker-blue" alt="Self Hosted">
</p>

**JobSeeker AI** is an AI-powered job search and career management platform designed to bring the entire job-hunting process into one organized workspace.

From tracking job applications and managing resumes to analyzing job descriptions, evaluating resume compatibility, discovering opportunities, and interacting with AI agents, JobSeeker AI helps make the job search process more intelligent and efficient.

---

## Table of Contents

- [Overview](#overview)
- [Why JobSeeker AI?](#why-jobseeker-ai)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [Application Features in Detail](#application-features-in-detail)
  - [Dashboard](#1-dashboard)
  - [Job Application Tracker](#2-job-application-tracker)
  - [Resume Management](#3-resume-management)
  - [AI Resume Review](#4-ai-resume-review)
  - [Intelligent Job Matching](#5-intelligent-job-matching)
  - [Automated Job Discovery](#6-automated-job-discovery)
  - [AI Assistant](#7-ai-assistant)
  - [Interview Management](#8-interview-management)
  - [Task and Activity Management](#9-task-and-activity-management)
  - [Company and Contact Management](#10-company-and-contact-management)
  - [Question Bank](#11-question-bank)
  - [Backup and Restore](#12-backup-and-restore)
  - [AI Usage Monitoring](#13-ai-usage-monitoring)
- [MCP Server and AI Agent Integration](#mcp-server-and-ai-agent-integration)
- [Supported AI Providers](#supported-ai-providers)
- [Updating the Application](#updating-the-application)
- [Project Structure](#project-structure)
- [Future Enhancements](#future-enhancements)
- [Acknowledgements](#acknowledgements)

## Overview

Finding a job involves multiple activities: searching for openings, preparing resumes, applying to companies, tracking application statuses, preparing for interviews, and communicating with recruiters.

Managing these activities across multiple websites, spreadsheets, and documents can become difficult.

JobSeeker AI brings these activities together in a single platform.

The application combines traditional job management functionality with AI-powered capabilities to help users:

- Organize job applications and monitor their progress.
- Manage multiple resumes and documents.
- Review resumes using AI.
- Compare resumes against job descriptions.
- Discover job opportunities from supported job boards.
- Generate job-specific cover letters.
- Organize interviews and interview questions.
- Connect AI agents through the Model Context Protocol (MCP).
- Monitor AI usage and provider performance.

## Why JobSeeker AI?

- **Centralized job search:** Manage applications, resumes, interviews, contacts, and tasks from one platform.
- **AI-powered assistance:** Use AI to analyze resumes, match jobs, and assist with job-related activities.
- **Automated discovery:** Find opportunities from supported company job boards.
- **Personal organization:** Keep track of application progress, interview rounds, and follow-up activities.
- **AI agent integration:** Allow compatible AI clients to interact with supported application tools through MCP.
- **Self-hosted deployment:** Run the application using Docker and manage your own deployment environment.
- **Flexible AI providers:** Configure supported local or cloud-based AI providers.

## Key Features

| Feature | Description |
|---|---|
| Job Application Tracker | Track companies, positions, application dates, and statuses. |
| Monitoring Dashboard | View job search progress and activities. |
| Resume Management | Store, import, and export resumes. |
| AI Resume Review | Analyze resumes and receive improvement suggestions. |
| Intelligent Job Matching | Evaluate how closely a resume matches a job description. |
| Automated Job Discovery | Search supported job boards for relevant opportunities. |
| AI Assistant | Use conversational AI for supported job-search tasks. |
| Cover Letter Generation | Generate job-specific cover letters. |
| Interview Management | Organize interview rounds and preparation questions. |
| Task Management | Track follow-ups and job-search activities. |
| Company Management | Organize companies and their associated opportunities. |
| Contact Management | Maintain recruiter and interviewer information. |
| Question Bank | Store and organize interview questions. |
| Backup and Restore | Export and restore application data. |
| AI Usage Monitoring | Track AI provider usage and request performance. |
| MCP Integration | Connect compatible AI clients to supported application tools. |

## Technology Stack

The application uses a modern web application architecture.

The following technologies are represented in the project:

- **Frontend:** Next.js, React, TypeScript, Tailwind CSS.
- **Backend:** Next.js server-side functionality and API routes.
- **Database:** PostgreSQL.
- **ORM:** Prisma.
- **AI Integration:** Vercel AI SDK and supported AI provider integrations.
- **Agent Integration:** Model Context Protocol (MCP).
- **Deployment:** Docker and Docker Compose.
- **Local AI:** Ollama support.

## Quick Start

### Prerequisites

Before running JobSeeker AI, make sure you have:

- Git installed.
- Docker Desktop installed and running.
- A supported operating system.
- An AI provider API key if you intend to use a cloud AI provider.

### 1. Clone the repository

```bash
git clone https://github.com/komalidasari3003/Job-Search-Assistanttt.git
cd Job-Search-Assistanttt
```

### 2. Configure environment variables

Create your local environment file using the example:

```bash
cp .env.example .env
```

Review the environment variables and configure them according to your setup.

### 3. Start the application

```bash
docker compose up -d --build
```

### 4. Open JobSeeker AI

Once the application is running, open:

```text
http://localhost:3737
```

Create your account and start organizing your job search.

> The first startup may take additional time while Docker downloads images and initializes the application and database.

## Configuration

Environment variables are configured in the `.env` file located beside `docker-compose.yml`.

| Variable | Purpose |
|---|---|
| `TZ` | Sets the application timezone. |
| `AUTH_SECRET` | Secret used for authentication configuration. |
| `ENCRYPTION_KEY` | Used to encrypt stored provider credentials. |
| `NEXTAUTH_URL` | Defines the application URL. |
| `MCP_ENABLED` | Controls whether MCP functionality is enabled. |
| `DATABASE_URL` | Configures the database connection when using an external database. |
| `BUNDLED_DB` | Controls the bundled PostgreSQL database service. |

**Security:** Keep `.env` private. Never commit API keys, passwords, database credentials, or other secrets to GitHub. Keep your encryption key safe and do not change it after storing encrypted credentials.

---

## Application Features in Detail

### 1. Dashboard

The dashboard provides a centralized overview of the user's job search.

It helps users understand their application progress and stay organized.

Key capabilities:

- View job application activity.
- Monitor application progress.
- Review job-search statistics.
- Keep track of daily goals and activities.

### 2. Job Application Tracker

The Job Application Tracker helps users maintain a structured record of their applications.

Users can manage:

- Company names.
- Job titles.
- Job descriptions.
- Application dates.
- Locations.
- Application statuses.
- Related notes and activities.

It provides a centralized view of the opportunities users have applied for.

### 3. Resume Management

The Resume Management module allows users to organize their resumes within the application.

Key capabilities:

- Store multiple resumes.
- Upload existing PDF and Word documents.
- Import resume information using AI-assisted extraction.
- Organize resume details.
- Export resumes as PDF documents.

The resume import functionality can extract structured information such as contact details, professional summaries, skills, experience, education, and certifications for user review.

### 4. AI Resume Review

The AI Resume Review feature helps users evaluate their resumes and identify areas for improvement.

It can provide:

- Resume analysis.
- Feedback on resume content.
- Suggestions for improvement.
- Evaluation of important resume sections.
- Overall review results and scores.

The purpose is to help candidates improve how they present their skills, education, and professional experience.

### 5. Intelligent Job Matching

The Job Matching feature evaluates how relevant a resume is to a particular job description.

The process involves:

1. Selecting a resume.
2. Opening a job opportunity.
3. Providing the resume and job context to the AI functionality.
4. Analyzing the compatibility between the candidate's profile and job requirements.
5. Generating a match score, recommendation, and supporting feedback.

This helps candidates understand how their experience and skills relate to a particular opportunity.

### 6. Automated Job Discovery

Automated Job Discovery helps users identify opportunities from supported company job boards.

The application supports integrations with:

- **Greenhouse:** Discover job listings from supported company boards.
- **Lever:** Retrieve job opportunities from supported Lever boards.
- **Ashby:** Discover positions from supported Ashby boards.

Users can configure companies and target job preferences.

The discovery workflow can:

1. Retrieve available job listings.
2. Identify relevant job opportunities.
3. Evaluate listing relevance against target titles, skills, and resume information.
4. Apply AI-based job matching to selected candidates.
5. Present discovered opportunities for user review.

Users can decide which opportunities to add to their job tracker.

### 7. AI Assistant

The AI Assistant provides a conversational interface for supported job-search activities.

Instead of navigating through different sections for every operation, users can interact with the assistant through a chat interface.

Supported use cases include:

**Resume Review**

Ask the assistant to analyze a selected resume and provide feedback.

**Job Matching**

Ask the assistant to evaluate the compatibility between a resume and the currently selected job.

**Cover Letter Generation**

Generate a cover letter using the resume, job description, and relevant context.

**Adding Jobs Through Chat**

Paste a job posting and ask the assistant to extract relevant details.

The assistant can identify:

- Company.
- Job title.
- Location.
- Salary information when available.
- Job description.
- Relevant tags.

The extracted details are presented for confirmation before being saved.

The AI Assistant uses supported tools to perform application operations rather than relying only on conversational text generation.

### 8. Interview Management

The Interview Management module helps users organize their interview process.

Users can maintain:

- Interview rounds.
- Interview dates.
- Interviewers.
- Preparation questions.
- Interview notes.
- Outcomes and progress.

It provides a structured way to prepare for interviews and maintain a record of previous interview experiences.

### 9. Task and Activity Management

The task and activity modules help users organize their job-search workflow.

Examples include:

- Preparing for interviews.
- Following up with recruiters.
- Updating resumes.
- Researching companies.
- Completing application-related tasks.
- Tracking job-search activities.

This helps users maintain consistency throughout their job search.

### 10. Company and Contact Management

**Company Management**

Users can maintain company information and associate job opportunities with the corresponding organizations.

**Contact Management**

Users can organize recruiter, interviewer, and professional contact information.

Contacts can be associated with relevant companies and job opportunities.

### 11. Question Bank

The Question Bank provides a centralized collection of interview questions and answers.

Users can:

- Save interview questions.
- Add answers and explanations.
- Organize questions by skill.
- Build a personal interview preparation library.

### 12. Backup and Restore

The Backup and Restore functionality helps users protect their application data.

Users can export application data into a backup archive and restore it when needed.

This is useful when migrating or recovering an application installation.

### 13. AI Usage Monitoring

AI Usage Monitoring provides visibility into AI activity within the application.

Depending on the configured provider and available usage information, users can monitor:

- AI requests.
- Token usage.
- Response times.
- Provider information.
- Models.
- Request failures.

This helps users understand and monitor their AI usage.

---

## MCP Server and AI Agent Integration

JobSeeker AI includes Model Context Protocol (MCP) integration to allow compatible AI clients to interact with supported application functionality.

### What is MCP?

The Model Context Protocol is a standard that allows AI applications and agents to communicate with external tools and services through a structured interface.

Instead of manually switching between applications, users can connect an MCP-compatible client to supported JobSeeker AI tools.

### What can an AI agent do?

Supported use cases include:

- Adding job applications.
- Creating or associating company records.
- Adding interview questions to the Question Bank.
- Using supported application operations through an AI client.

For example, a user can ask an AI agent:

```text
Add this job to JobSeeker AI:

Company: Example Technologies
Role: Python Developer
Location: Bengaluru
Description: Looking for a Python developer with experience in APIs and databases.
```

The agent can use the available MCP tools to process the request and return the result.

### Connecting an MCP Client

**Step 1: Generate an MCP access token**

1. Sign in to JobSeeker AI.
2. Navigate to Settings.
3. Open MCP Access.
4. Generate a new token.
5. Give the token a name and choose its expiry.
6. Copy the token and configuration details securely.

**Step 2: Configure your MCP client**

For clients supporting the `streamable-http` transport, use the configuration provided by the application's MCP access settings.

Example configuration:

```json
{
  "mcpServers": {
    "jobseeker-ai": {
      "type": "streamable-http",
      "url": "http://localhost:3737/api/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCP_TOKEN"
      }
    }
  }
}
```

Replace the URL and token with the actual values generated by your JobSeeker AI installation.

**Step 3: Connect and test**

Restart or reconnect your MCP client and verify that it can discover and invoke the supported JobSeeker AI tools.

> Keep MCP access tokens private. Never publish them in your repository or documentation.

---

## Supported AI Providers

JobSeeker AI supports configurable AI providers, depending on the application's provider integrations.

### Ollama

Ollama allows users to run supported AI models locally.

Benefits:

- Local model execution.
- No cloud API key required.
- Greater control over where model processing happens.

### OpenAI

OpenAI models can be configured through an API key.

Users can select supported models for AI-powered application features.

### Google Gemini

Google Gemini can be configured using a Gemini API key.

### DeepSeek

DeepSeek models can be configured through the provider's API.

### OpenRouter

OpenRouter provides access to multiple supported AI models through a unified API.

**Important:** AI features that depend on tool calling or structured outputs require a compatible model. Check the application's provider settings and model compatibility before selecting a model.

---

## Updating the Application

To rebuild and restart the application after updating the code, run:

```bash
docker compose up -d --build
```

To inspect running containers:

```bash
docker compose ps
```

To view application logs:

```bash
docker compose logs -f app
```

To stop the application:

```bash
docker compose down
```

> Do not use `docker compose down -v` unless you intentionally want to remove associated persistent volumes and understand the data-loss implications.

## Project Structure

The project is organized into application, database, configuration, and supporting modules.

A simplified overview:

```text
JobSeeker-AI/
│
├── app/                 # Application pages and routes
├── components/          # Reusable UI components
├── lib/                 # Shared application logic and utilities
├── prisma/              # Database schema and migrations
├── public/               # Static assets
├── scripts/              # Supporting scripts
├── tests/                # Test files
│
├── docker-compose.yml    # Docker services configuration
├── Dockerfile            # Application container build
├── package.json          # Project dependencies and scripts
├── .env.example          # Example environment configuration
└── README.md              # Project documentation
```

The exact directory structure may vary as the application evolves.

## Future Enhancements

Potential areas for continued development include:

- Additional job-board integrations.
- More advanced resume-to-job matching.
- Improved AI agent workflows.
- Expanded interview preparation capabilities.
- Additional analytics for job-search progress.
- More AI provider integrations.

## Acknowledgements

JobSeeker AI uses and builds upon technologies from the open-source ecosystem.

Key technologies include:

- [React](https://github.com/facebook/react)
- [Next.js](https://github.com/vercel/next.js)
- [Tailwind CSS](https://github.com/tailwindlabs/tailwindcss)
- [Prisma](https://github.com/prisma/prisma)
- [PostgreSQL](https://github.com/postgres/postgres)
- [Vercel AI SDK](https://github.com/vercel/ai)
- [Ollama](https://github.com/ollama/ollama)

## Support

If you find JobSeeker AI useful, consider starring the repository and sharing feedback.

**JobSeeker AI — Making the job search journey smarter, simpler, and more organized.**
