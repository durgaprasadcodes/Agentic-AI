# LangChain Tools Roadmap

A streamlined, phase-by-phase guide to giving LangChain agents access to the web, code execution, APIs, databases, external apps, and human approval.

```mermaid
flowchart LR
    A[Search] --> B[Code Execution] --> C[APIs & Browser] --> D[Data & Files] --> E[Integrations] --> F[Human-in-the-Loop]
```

## Phase 1: Search & Retrieval

| Tool | Purpose | Practice Task |
| :--- | :--- | :--- |
| `TavilySearch` | LLM-optimized web search with snippets & URLs | Research a topic and return sourced findings |
| `DuckDuckGoSearchRun` | Free web search (no API key) | Search latest Python features and summarize |
| `WikipediaQueryRun` | Encyclopedic lookups | Explain a technical concept from Wikipedia |
| `ArxivQueryRun` | Scientific preprints & abstracts | Find recent papers on RAG |
| `YouTubeSearchTool` | Video search & links | Find LangGraph tutorial videos |
| `BraveSearch` | Privacy-focused ranked web search | Compare results against another search tool |

## Phase 2: Code Execution

| Tool | Purpose | Practice Task |
| :--- | :--- | :--- |
| `PythonREPLTool` | Dynamic Python execution | Calculate statistics from a small dataset |
| `ShellTool` | Terminal command execution | Inspect a project directory structure |

> **Safety:** Restrict environments, allowlist commands, and never give untrusted agents raw host access.

## Phase 3: APIs & Browser Automation

| Tool | Purpose | Practice Task |
| :--- | :--- | :--- |
| `RequestsToolkit` | HTTP requests (GET, POST, PUT, DELETE) | Fetch data from a public REST API |
| `PlaywrightBrowserToolkit` | Dynamic web navigation & scraping | Visit a docs page and extract specific info |

> **Safety:** Validate URLs, protect credentials, rate-limit requests, and confirm state-changing actions.

## Phase 4: Databases & Files

| Tool | Purpose | Practice Task |
| :--- | :--- | :--- |
| `SQLDatabaseToolkit` | Schema inspection & SQL querying | Query a PostgreSQL DB in natural language |
| `FileManagementToolkit` | Read, write, move, and delete files | Organize files inside a sandboxed test folder |
| `create_retriever_tool` | Vector store search (pgvector, Qdrant, Chroma) | Retrieve relevant document chunks for Q&A |

> **Safety:** Use read-only DB credentials, restrict file access to a root directory, and require approval for deletions.

## Phase 5: External Integrations

| Tool | Purpose | Practice Task |
| :--- | :--- | :--- |
| `GitHubToolkit` | Repos, issues, PRs, and code | Summarize open issues in a repository |
| `GmailToolkit` | Read emails and create/send drafts | Find an email and prepare a reply draft |
| `OpenWeatherMapAPIWrapper` | Weather data | Answer weather queries for a city |

> **Safety:** Use minimal scoped credentials and prefer drafts/previews over sending or mutating external data.

## Phase 6: Human Interaction

| Tool | Purpose | Practice Task |
| :--- | :--- | :--- |
| `HumanInputRun` | Pause workflow for user input/approval | Require approval before sending emails or deleting data |

---

## Priority Guide

* **Learn First:** `TavilySearch`, `PythonREPLTool`, `RequestsToolkit`, `SQLDatabaseToolkit`, `create_retriever_tool`
* **High Priority:** `PlaywrightBrowserToolkit`, `ShellTool`, `GitHubToolkit`, `HumanInputRun`
* **Project-Based:** `FileManagementToolkit`, `GmailToolkit`
* **As Needed:** `DuckDuckGoSearchRun`, `BraveSearch`, `WikipediaQueryRun`, `ArxivQueryRun`, `YouTubeSearchTool`, `OpenWeatherMapAPIWrapper`

## Study Loop (Per Tool)

1. **Test standalone** (no agent) to learn inputs, outputs, and auth.
2. **Connect to an LLM** and observe schema/tool-call generation.
3. **Evaluate routing** (does it pick the tool only when needed?).
4. **Add failure handling & safeguards** (bad inputs, timeouts, permissions, approvals).

## Next Step

Move to **LangGraph** to manage state, conditional routing, persistence, interrupts, and production human-in-the-loop workflows.
