# JobSeeker AI

**The self-hosted AI-powered job search assistant with intelligent resume reviews, job matching, automated job discovery, and AI agent integration.**

<p align="center">
  <a href="YOUR_LIVE_DEMO_URL">Live Demo</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#ai-assistant-in-app-chat">AI Assistant</a> ·
  <a href="#mcp-server-ai-agent-integration">MCP Setup</a> ·
  <a href="#evaluation-metrics">Evaluation Metrics</a> ·
  <a href="#help">Help</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-JobSeeker%20AI-blue" alt="JobSeeker AI">
  <img src="https://img.shields.io/badge/Self--Hosted-Docker-blue" alt="Self Hosted">
  <img src="https://img.shields.io/badge/AI-Powered-purple" alt="AI Powered">
  <img src="https://img.shields.io/badge/Database-PostgreSQL-blue" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/MCP-Integrated-green" alt="MCP Integrated">
</p>

Track every job application, receive AI-powered resume reviews and job matches, and discover new opportunities automatically — all from one centralized platform.

🔒 **Self-hosted** · 🤖 **Local AI via Ollama or cloud AI providers** · 🔌 **MCP server for Claude Desktop, Hermes, OpenClaw, and other compatible AI clients**

⭐ If JobSeeker AI helps your job search, consider giving the repository a star!

---

## Table of Contents

- [Overview](#overview)
- [Why JobSeeker AI?](#why-jobseeker-ai)
- [Application Screenshots](#application-screenshots)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Quick Start](#quick-start)
- [Configuration](#configuration-optional)
- [Updating](#updating-jobseeker-ai)
- [Features in Detail](#features-in-detail)
  - [AI Assistant](#ai-assistant-in-app-chat)
  - [PDF Resume Export](#pdf-resume-export)
  - [Resume Import](#resume-import)
  - [Automated Job Discovery](#automated-job-discovery)
  - [MCP Server](#mcp-server-ai-agent-integration)
- [Evaluation Metrics](#evaluation-metrics)
- [Supported AI Model Providers](#supported-ai-model-providers)
- [Project Structure](#project-structure)
- [Help](#help)
- [Contributing](#contributing)
- [Technology and Credits](#technology-and-credits)
- [Support the Project](#support-the-project)

---

## Overview

**JobSeeker AI** is an AI-powered job search and career management platform designed to organize the entire job-hunting process in one place.

Finding a job involves multiple activities: discovering opportunities, preparing resumes, applying to companies, tracking application statuses, preparing for interviews, and communicating with recruiters. Managing these activities across different websites, spreadsheets, documents, and notes can become difficult.

JobSeeker AI brings these activities together in one centralized workspace.

The platform combines job application management with AI-powered capabilities to help job seekers:

- Organize and track job applications.
- Analyze resumes and receive improvement suggestions.
- Evaluate compatibility between resumes and job descriptions.
- Generate personalized cover letters.
- Discover relevant job opportunities automatically.
- Manage interviews, recruiters, contacts, and tasks.
- Connect AI agents to application functionality through MCP.

I originally developed this project under the name **JobSync** and later renamed it to **JobSeeker AI** to better represent its purpose and vision.

## Why JobSeeker AI?

**One place for your entire job search:** Manage applications, resumes, contacts, interviews, tasks, and AI assistance in one centralized workspace instead of scattered spreadsheets, notes, and browser tabs.

**AI-powered career assistance:** Analyze resumes, evaluate job compatibility, generate cover letters, and simplify repetitive job-search activities.

**Automated job discovery:** Find new opportunities through supported company job boards and evaluate their relevance.

**Privacy-focused:** Self-host the application and maintain control over your deployment and application data.

**Flexible AI integration:** Run supported models locally through Ollama or configure cloud AI providers using your own API keys.

**AI agent integration:** Connect compatible AI clients through the Model Context Protocol (MCP).

**Organized application tracking:** Monitor job-search progress, interview rounds, contacts, activities, and follow-ups.

---

## Application Screenshots

### JobSeeker AI Dashboard

The dashboard provides a centralized overview of job applications, activities, daily goals, progress tracking, and AI assistance.

![JobSeeker AI Dashboard](screenshots/JobSeeker%20AI%20Dashboard%20Overview.png)

### AI-Powered Job Matching

Analyze job descriptions and evaluate how well your resume matches a particular opportunity using AI-powered job matching.

![JobSeeker AI Job Matching](screenshots/jobseeker-ai-jobmatch.png)

---

## Key Features

| Feature | Description |
|---|---|
| Application Tracker | Record and manage applications, companies, job titles, dates, and statuses. |
| Monitoring Dashboard | View job-search progress, activity, statistics, and daily goals. |
| Resume Management | Store resumes, import PDF and Word files, and export resumes as PDFs. |
| AI Resume Review | Analyze resumes and receive scores and written improvement suggestions. |
| Intelligent Job Matching | Evaluate resume compatibility against job descriptions. |
| Automated Job Discovery | Schedule searches across supported company job boards. |
| Task Management | Organize job-search tasks and follow-up activities. |
| Activity Tracking | Record activities and monitor time spent. |
| Job Timeline | Record hiring stages, interviewers, and interview questions. |
| Interview Management | Organize interview rounds, preparation questions, and outcomes. |
| Contact Management | Manage recruiters, interviewers, and professional references. |
| Company Pages | Maintain company information, associated jobs, contacts, and links. |
| Question Bank | Build a personal library of interview questions and answers. |
| Backup and Restore | Export and restore application data. |
| AI Assistant | Review resumes, match jobs, generate cover letters, and add jobs through chat. |
| AI Usage Monitoring | Monitor tokens, response times, and AI request failures. |
| MCP Integration | Connect compatible AI agents to supported application tools. |

---

## Technology Stack

JobSeeker AI uses a modern web application architecture combining frontend development, backend functionality, database management, AI integrations, and containerized deployment.

| Technology | Purpose |
|---|---|
| React | Building reusable user interface components. |
| Next.js | Web application framework and server-side functionality. |
| TypeScript | Type-safe application development. |
| Tailwind CSS | Responsive UI styling. |
| Shadcn UI | Reusable interface components. |
| PostgreSQL | Relational database. |
| Prisma | Database ORM and data access. |
| Vercel AI SDK | AI model and provider integration. |
| Ollama | Local AI model execution. |
| Model Context Protocol | AI agent and tool integration. |
| Docker | Containerization and deployment. |
| Tiptap | Rich-text editing. |
| Nivo | Data visualization. |

---

## Quick Start

Make sure Docker Desktop is installed and running before starting.

### Prerequisites

- Git
- Docker Desktop
- A supported operating system
- An AI provider API key if you intend to use a cloud AI provider

### 1. Clone the repository

```bash
git clone https://github.com/komalidasari3003/Job-Search-Assistanttt.git
cd Job-Search-Assistanttt
```

If your application files are inside the `jobsync-main` directory, enter that directory:

```bash
cd jobsync-main
```

### 2. Configure environment variables

Create your local environment file using the example:

```bash
cp .env.example .env
```

Review the environment variables and configure them according to your deployment.

### 3. Start the application

```bash
docker compose up -d --build
```

The first startup may take additional time while Docker downloads or builds the required images and initializes the application and database.

### 4. Open JobSeeker AI

Open the following address in your browser:

```text
http://localhost:3737
```

Create your account and start organizing your job search.

**AI provider configuration:** API keys for supported AI providers can be configured in Settings after signing in.

---

## Configuration (Optional)

Environment variables are configured in a `.env` file beside `docker-compose.yml`.

Copy `.env.example` to `.env` and review the configuration.

| Variable | Description |
|---|---|
| `TZ` | Sets your timezone, for example `Asia/Kolkata`. Useful when running on a remote server to avoid activity time shifts. |
| `AUTH_SECRET` | Secret used for authentication. Check the environment example for the application's generation behavior. |
| `ENCRYPTION_KEY` | Encrypts API keys stored in application settings. Set a secure value before adding provider credentials and never change it afterwards, or previously encrypted keys may become unrecoverable. |
| `NEXTAUTH_URL` | The address used to access JobSeeker AI. For remote deployments, configure the server's IP address or hostname. |
| `MCP_ENABLED` | Controls whether the MCP server is enabled. |
| `DATABASE_URL` | Leave unset to use the bundled PostgreSQL database. For an external database, configure the connection string and set `BUNDLED_DB=0`. |
| `BUNDLED_DB` | Controls whether the bundled PostgreSQL database service is started. |

### Security Recommendations

- Never commit your `.env` file to GitHub.
- Never expose API keys, database passwords, authentication secrets, or MCP tokens.
- Keep your encryption key backed up securely.
- Do not change the encryption key after storing encrypted provider credentials.
- Use secure database credentials.
- Configure HTTPS for public deployments.

The bundled PostgreSQL image includes the `pgvector` extension. An external PostgreSQL installation may also need this extension for features that rely on vector storage.

---

## Updating JobSeeker AI

To rebuild and restart the application after updating the source code, run the following command from the project directory:

```bash
docker compose up -d --build
```

To check running containers:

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

**Important:** Do not use `docker compose down -v` unless you intentionally want to remove persistent database volumes and understand the data-loss implications.

---

# Features in Detail

## AI Assistant (In-App Chat)

The AI Assistant brings JobSeeker AI's AI-powered capabilities into a single conversational interface.

Instead of navigating away from the current page, the assistant opens in a docked chat panel. Users can continue viewing and working with the application while the assistant processes their requests.

Open the AI Assistant using the button in the application header. Certain actions, such as reviewing a resume or matching a job, can also open the assistant automatically.

### What can you ask the AI Assistant?

#### 1. Resume Review

Request a complete AI-powered review of any of your resumes.

The assistant can:

- Analyze resume content.
- Evaluate important resume sections.
- Generate scores and written feedback.
- Identify areas that could be improved.
- Save the review to the associated resume for later reference.

#### 2. Job Matching

Evaluate how well a selected resume matches the job currently being viewed.

The assistant provides:

- A job match score.
- A recommendation.
- Written compatibility analysis.
- Feedback about how the resume relates to job requirements.

The generated match is saved to the job so users can revisit the analysis later.

#### 3. Cover Letter Generation

Generate a job-specific cover letter using the selected resume and job description.

The assistant can also use guidance from an earlier job match to make the cover letter more relevant.

Generated letters are saved to the user's documents. Generating another letter creates a new document rather than replacing the previous one.

#### 4. Add a Job from a Job Posting

Users can paste a job description directly into the AI Assistant and request that it be added to the application tracker.

The assistant extracts relevant information, including:

- Company name.
- Job title.
- Location.
- Salary information when available.
- Job description.
- Tags and other relevant details.

The extracted information is displayed on a confirmation card before it is saved.

Nothing is added to the database until the user confirms the operation.

The original pasted job description is retained rather than being replaced with an AI-generated summary.

### Context and Safety

The assistant operates with controlled access to application information.

Its available context is limited to the selected resume and the job currently being viewed, rather than unrestricted access to all application records.

Pasted job descriptions are treated as untrusted input. Instructions embedded inside job postings should not be treated as commands to perform unrelated operations.

### Model Requirements

Select a compatible AI model under:

**Settings → AI Settings**

The model must support the tool-calling capabilities required by the assistant. If a compatible model is not configured, the application should notify the user rather than silently treating a tool operation as completed.

---

## PDF Resume Export

JobSeeker AI allows users to export resumes as professionally formatted PDF documents directly from the resume page.

Available layouts include:

- **Simple:** A clean and straightforward resume layout.
- **Professional:** A more polished presentation.

If a PDF attachment already exists, the application can prompt the user to replace the existing attachment or download the newly generated PDF without replacing it.

---

## Resume Import

Users can import existing resumes from:

- PDF files.
- Microsoft Word `.docx` documents.

AI-assisted extraction identifies structured resume information, including:

- Contact information.
- Professional summary.
- Skills.
- Work experience.
- Education.
- Certifications.

The extracted information is displayed in individual review cards.

Users can accept or skip individual sections before saving the information to their resume.

This review process allows users to verify extracted details instead of automatically accepting every AI-generated result.

---

## Automated Job Discovery

Automated Job Discovery helps users find relevant job opportunities without manually checking multiple company career pages.

Users can configure automated searches and schedule them to retrieve new openings from supported job boards.

The discovered opportunities are evaluated against target job titles, skills, and resume information.

### Greenhouse

Track specific companies using a built-in company directory or by providing a Greenhouse board URL.

The discovery process:

1. Retrieves published positions from configured company boards.
2. Identifies relevant job listings.
3. Calculates a fast local relevance score against target titles, skills, and resume information.
4. Sends only the highest-ranking candidates for AI-based matching to help control AI usage.

No Greenhouse API key is required for the described public-board discovery workflow.

### Lever

Search supported companies through a built-in company directory or a provided Lever board URL.

The integration:

- Retrieves published job opportunities.
- Resolves the appropriate regional API endpoint, including `lever.co` or `eu.lever.co`.
- Preserves available remote, hybrid, and onsite information.
- Evaluates listings against configured job-search preferences.

No Lever API key is required for the described public-board discovery workflow.

### Ashby

Discover opportunities through supported Ashby company boards.

Users can select companies from the available directory or provide a board URL.

The discovery process retrieves published positions and evaluates their relevance against configured preferences.

No API key is required for the described public-board discovery workflow.

### Reviewing Discovered Jobs

Discovered opportunities are presented for user review.

Users can:

- Accept relevant opportunities and add them to the job tracker.
- Dismiss opportunities that are not relevant.
- Review job information before deciding whether to apply.

More job-board integrations can be added as the application evolves.

---

## MCP Server (AI Agent Integration)

JobSeeker AI exposes a Model Context Protocol (MCP) server that allows compatible AI agents and external clients to interact with supported application functionality.

MCP provides a structured way for AI applications to discover and invoke tools exposed by another application.

With MCP integration, users can interact with JobSeeker AI through compatible clients such as Claude Desktop, Hermes, OpenClaw, and other supported MCP clients.

### What is MCP?

The Model Context Protocol is a standard that allows AI applications to communicate with external tools and services through a structured interface.

Instead of manually switching between applications, users can connect an MCP-compatible client to supported JobSeeker AI tools.

### Use Cases

Imagine browsing a job posting or reading an interview question somewhere else.

Instead of switching to JobSeeker AI and entering everything manually, you can ask your connected AI agent to perform a supported operation.

**Example 1: Add a job application**

```text
Add this job to JobSeeker AI:

Senior Backend Engineer at Acme Corp.

Location: Bengaluru

Job description:
Looking for an experienced backend engineer
with Python, REST APIs, and database knowledge.
```

**Example 2: Add an interview question**

```text
I was asked this question in an interview.

Add it to my JobSeeker AI Question Bank:

Question: How would you design a rate limiter?

Answer: A rate limiter controls how many requests
a user or client can make within a specified period.
```

### How MCP Integration Works

The connected AI agent uses the MCP server to discover available tools and invoke supported operations.

For a job creation request, the workflow can:

1. Receive job information from the user.
2. Identify the company, job title, location, and tags.
3. Resolve existing records or create new records where appropriate.
4. Report which information was matched and which was created.
5. Submit the supported operation with the required user approval.

When a job has a substantial description and a default resume has been configured in the user's profile, the integration can also analyze the job against that resume and save a job-match result.

The result can include a match score, recommendation, and written analysis.

### Step 1: Generate an MCP Access Token

1. Sign in to JobSeeker AI.
2. Navigate to **Settings → MCP Access**.
3. Click **Generate**.
4. Provide a token name, such as `Claude Desktop`.
5. Select an expiry period.
6. Copy the token and configuration snippets displayed by the application.

The full token is displayed only once. Store it securely.

### Step 2: Add JobSeeker AI to Your MCP Client

Use the connection configuration provided by the MCP Access settings page.

Compatible clients may include:

- Claude Desktop.
- Hermes.
- OpenClaw.
- Other clients supporting the configured MCP transport.

Use the generated endpoint and authentication details rather than guessing the configuration.

### Step 3: Connect and Test

1. Save the configuration in your MCP client.
2. Restart or reconnect the client if required.
3. Verify that the JobSeeker AI MCP server is available.
4. Ask the connected agent to perform a supported operation.
5. Confirm the result in JobSeeker AI.

### Self-Hosting on a Home Network

When connecting through a plain HTTP LAN address rather than localhost or HTTPS, some MCP remote clients may require an explicit HTTP allowance.

The original MCP remote setup uses the `--allow-http` option where required. Check the configuration generated by your application's Settings page.

**Security:** Never share MCP access tokens publicly or commit them to GitHub.

---

# Evaluation Metrics

JobSeeker AI uses AI-powered analysis to help evaluate the relationship between a candidate's resume and a job description.

Evaluating a job match is more than comparing keywords. A useful matching process should consider skills, experience, qualifications, responsibilities, and semantic relevance.

This section describes useful metrics for assessing job-matching quality and AI agent reliability. These are evaluation methods and should not be interpreted as proof that every metric is currently calculated automatically by the application.

## 1. Job Matching Evaluation

The purpose of job matching is to determine how relevant a candidate's resume is to a particular job description.

Important evaluation dimensions include:

| Evaluation Dimension | What It Measures |
|---|---|
| Skills Match | How well the candidate's technical and professional skills align with job requirements. |
| Experience Match | Whether the candidate's work experience is relevant to the required role and responsibilities. |
| Education Match | Alignment between educational qualifications and job requirements. |
| Responsibility Match | How closely the candidate's previous responsibilities relate to the job responsibilities. |
| Semantic Similarity | Whether the resume and job description express similar meaning, even when different words are used. |
| Keyword Coverage | How many important job-related terms and skills appear in the resume. |
| Qualification Alignment | Whether required qualifications and eligibility conditions are satisfied. |

These dimensions can be combined into a weighted matching approach.

For example, a conceptual scoring model could be:

\[
S = w_sS_s+w_eS_e+w_dS_d+w_rS_r+w_mS_m
\]

Where:

- \(S_s\) = Skills match.
- \(S_e\) = Experience match.
- \(S_d\) = Education match.
- \(S_r\) = Responsibility match.
- \(S_m\) = Semantic similarity.
- \(w_s,w_e,w_d,w_r,w_m\) = Configured weights.

The weights should sum to 1.

The resulting score can be normalized to a 0–100 scale if the individual components use a compatible scale.

**Important:** This is an illustrative evaluation formula, not a claim that the application currently implements these exact weights.

## 2. Classification Metrics

When job listings are classified as relevant or not relevant against a candidate profile, classification metrics can be used to evaluate the quality of those predictions.

| Metric | Meaning |
|---|---|
| Accuracy | Percentage of predictions that are correct. |
| Precision | Percentage of predicted relevant jobs that are actually relevant. |
| Recall | Percentage of all genuinely relevant jobs that are successfully identified. |
| F1-Score | Harmonic mean of precision and recall. |

### Precision

Precision measures how many jobs identified as relevant are genuinely relevant.

\[
Precision=\frac{TP}{TP+FP}
\]

### Recall

Recall measures how many genuinely relevant jobs were successfully identified.

\[
Recall=\frac{TP}{TP+FN}
\]

### F1-Score

F1-score balances precision and recall.

\[
F1=2\times\frac{Precision\times Recall}{Precision+Recall}
\]

Where:

- TP = True Positives.
- FP = False Positives.
- FN = False Negatives.
- TN = True Negatives.

For job discovery, precision helps reduce irrelevant recommendations, while recall helps avoid missing suitable opportunities.

## 3. Ranking Evaluation Metrics

Job discovery often returns multiple opportunities, so evaluating the ordering of recommended jobs is important.

Useful ranking metrics include:

**Precision@K**

Measures the proportion of relevant jobs among the top K recommendations.

\[
Precision@K=\frac{\text{Relevant jobs in top K}}{K}
\]

**Recall@K**

Measures the proportion of all relevant jobs found within the top K results.

\[
Recall@K=\frac{\text{Relevant jobs in top K}}{\text{Total relevant jobs}}
\]

**Mean Reciprocal Rank (MRR)**

Measures how highly the first relevant result appears in a ranked list.

\[
MRR=\frac{1}{N}\sum_{i=1}^{N}\frac{1}{rank_i}
\]

**Normalized Discounted Cumulative Gain (NDCG)**

Evaluates ranking quality while assigning greater importance to relevant results appearing higher in the recommendation list.

These metrics are useful when comparing different matching strategies or improving job recommendation ranking.

## 4. Semantic Similarity and Embedding Evaluation

Traditional keyword matching may miss relevant opportunities when resumes and job descriptions use different terminology.

For example:

- Resume: Python backend development.
- Job description: Server-side application development using Python and REST APIs.

The wording differs, but the concepts are closely related.

Semantic similarity helps identify this relationship.

Text embeddings represent text as numerical vectors that can be compared using cosine similarity.

\[
CosineSimilarity(A,B)=
\frac{A\cdot B}{\|A\|\|B\|}
\]

Where:

- A = Resume embedding.
- B = Job description embedding.
- The result indicates the directional similarity between the vectors.

Semantic similarity can help identify relevant jobs that keyword matching alone may overlook.

It should be evaluated against human-reviewed relevance labels rather than treated as a complete measure of job suitability.

## 5. AI Resume Review Evaluation

AI-generated resume feedback can also be assessed using several quality dimensions.

| Metric | Evaluation Purpose |
|---|---|
| Relevance | Whether feedback addresses the actual resume content. |
| Completeness | Whether important resume sections and issues are considered. |
| Factual Consistency | Whether feedback accurately reflects the information in the resume. |
| Actionability | Whether suggestions provide useful and practical improvements. |
| Consistency | Whether similar resumes receive reasonably consistent evaluations. |
| Hallucination Rate | How often the AI generates unsupported or incorrect claims. |

Human review is important when assessing the quality of AI-generated career recommendations.

## 6. AI Agent Evaluation Metrics

The AI Assistant and MCP integration can be evaluated using metrics related to tool execution and response quality.

| Metric | Description |
|---|---|
| Tool Call Success Rate | Percentage of tool calls completed successfully. |
| Task Completion Rate | Percentage of user requests completed as intended. |
| Parameter Accuracy | Whether the agent supplies correct parameters to tools. |
| Response Relevance | Whether the response addresses the user's request. |
| Groundedness | Whether generated responses are supported by available application data. |
| Error Rate | Percentage of failed or incorrect tool operations. |
| Latency | Time taken to complete an AI request or operation. |

These metrics help assess reliability, accuracy, and overall user experience.

## 7. Evaluation Approach

A practical evaluation workflow for job matching can follow these steps:

1. Collect a set of resumes and job descriptions.
2. Create human-reviewed relevance labels for each resume-job pair.
3. Run the matching process against the test dataset.
4. Compare predicted relevance with the human-reviewed labels.
5. Calculate precision, recall, F1-score, and ranking metrics.
6. Review false positives and false negatives.
7. Improve matching logic, prompts, and ranking strategies.
8. Repeat the evaluation using the same test dataset to compare results.

For AI-generated feedback and agent actions, manually review a representative sample of outputs for correctness, relevance, and safe execution.

**Note:** Evaluation scores depend on the quality of the test dataset, relevance labels, and chosen thresholds. Do not interpret an AI-generated job match score as a probability of getting hired.

---

## Supported AI Model Providers

AI provider API keys can be configured under:

**Settings → AI Settings**

JobSeeker AI supports local and cloud AI providers, depending on the configured integrations.

### Ollama (Local AI)

Ollama allows users to run supported AI models locally.

Benefits:

- Run models on your own machine.
- Avoid cloud API charges for local inference.
- Keep model processing within your local environment.
- Experiment with different supported models.

### OpenAI

Configure an OpenAI API key to use supported OpenAI models for AI-powered features.

### DeepSeek

Configure DeepSeek to access supported models through its API.

### Google Gemini

Connect Google Gemini using a Gemini API key.

### OpenRouter

Use OpenRouter to access supported models from multiple providers through a unified API.

### AI Model Compatibility

AI-powered features depend on model capabilities.

For the AI Assistant to execute application operations, the selected model must support the required structured output and tool-calling functionality.

A model that only generates ordinary text may respond conversationally without being able to execute application tools.

### Known-Good Models

The original project documentation identifies these as models tested end to end:

- `qwen3.5:9b` through Ollama.
- `deepseek-v4-flash`.
- `gpt-6` through OpenAI.

Other tool-calling models may also work, but compatibility depends on the provider integration and model capabilities.

---

## Project Structure

The application is organized into application pages, reusable components, database configuration, shared utilities, scripts, and tests.

A simplified overview:

```text
jobsync-main/
│
├── app/                  # Application pages and routes
├── components/           # Reusable UI components
├── lib/                  # Shared logic and utilities
├── prisma/               # Database schema and migrations
├── public/               # Static assets
├── screenshots/          # README screenshots
├── scripts/              # Supporting scripts
├── tests/                # Test files
│
├── docker-compose.yml    # Docker services configuration
├── Dockerfile             # Application container build
├── package.json           # Dependencies and scripts
├── .env.example           # Example environment variables
└── README.md              # Project documentation
```

The exact directory structure may vary as the application evolves.

---

## Help

Feature guides and usage documentation can be maintained in the project's GitHub Wiki.

Useful documentation topics include:

- Getting started.
- Managing job applications.
- Resume management.
- AI resume reviews.
- Job matching.
- Automated job discovery.
- Interview management.
- Data backup and restore.
- MCP access and configuration.
- PostgreSQL configuration and upgrades.

---

## Contributing

Contributions, bug reports, and suggestions can help improve JobSeeker AI.

If you want to contribute:

1. Fork the repository.
2. Create a new branch for your changes.
3. Implement and test your updates.
4. Submit a pull request with a clear explanation.

Please follow the repository's license and contribution guidelines where applicable.

---

## Technology and Credits

JobSeeker AI uses technologies from the open-source ecosystem.

| Technology | Purpose |
|---|---|
| React | Component-based user interface |
| Next.js | Application framework |
| Shadcn UI | Reusable UI components |
| Prisma | Database ORM |
| PostgreSQL | Relational database |
| Tailwind CSS | Styling and responsive layouts |
| Tiptap | Rich-text editing |
| Nivo | Data visualization |
| Vercel AI SDK | AI model and provider integration |
| Ollama | Local AI model execution |
| Model Context Protocol | AI agent and tool integration |
| Docker | Containerization and deployment |

---

## Support the Project

If JobSeeker AI helps make your job search easier, consider giving the repository a star on GitHub.

Your feedback, suggestions, and contributions are valuable.

**JobSeeker AI — Making the job search journey smarter, simpler, and more organized.**
