# Oh My Work

A containerised personal work management web app. Aggregates work items from your integrations alongside personal tasks and recurring operational checklists into a single unified view.

## v0.1 — What's included

| Feature | Description |
|---|---|
| Personal tasks | Ad-hoc tasks, learning items, and 1:1 follow-ups with status tracking and labels |
| Recurring checklists | Templates for daily, weekly, monthly, quarterly, and annual routines — auto-generated instances with completion tracking |
| Azure DevOps | Work items assigned to you, synced via Personal Access Token |
| Microsoft Planner | Tasks assigned to you across all accessible plans, synced via Personal Access Token |
| Unified dashboard | Today view (tasks due today + active checklists) and All Work view (everything, filterable) |
| Authentication | Email and password registration with JWT session management |

## Stack

| Layer | Technology |
|---|---|
| Frontend | React 19, TypeScript, Vite, shadcn/ui |
| Backend | FastAPI, Python 3.14, SQLAlchemy 2 (async), Pydantic v2 |
| Database | PostgreSQL 16 |
| Containers | Docker Compose / Podman |

## Getting Started

```bash
docker compose up
```

Frontend: http://localhost:3000  
Backend API docs: http://localhost:8000/docs

## Roadmap

| Version | Goal |
|---|---|
| **v0.1** | MVP — personal tasks, checklists, Azure DevOps + MS Planner *(current)* |
| v0.2 | GitHub and Jira integrations |
| v0.3 | Social OAuth (Google, GitHub, Microsoft / Entra ID) |
| v0.4 | Trello, Linear, GitLab, Asana, Monday.com, ClickUp, Shortcut |
| v0.5 | Notion |
| v1.x | Team workspaces, multi-user, role-based access |
| v2.x | Public SaaS |

## Project

```
roadmap.md        Release plan (v0.1 → v2.0)
docs/             Architecture, requirements, design
features/         Feature definitions and user stories
AGENT_todo.md     Active development tasks
Intent.md         Project vision
```

