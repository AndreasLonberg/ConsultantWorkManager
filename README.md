# Oh My Work

A containerised personal work management web application that aggregates work items from GitHub, GitLab, Azure DevOps, Microsoft Planner, Jira, Trello, Linear, Asana, Monday.com, Notion, ClickUp, and Shortcut alongside personal tasks and recurring operational checklists — all in a single unified view.

## Stack

| Layer | Technology |
|---|---|
| Frontend | React 19, TypeScript, Vite, shadcn/ui |
| Backend | FastAPI (Python 3.12), SQLAlchemy, Pydantic v2 |
| Database | PostgreSQL 16 |
| Containerisation | Docker Compose |

## Quick Start

```bash
docker compose up
```

Frontend: http://localhost:3000  
Backend API docs: http://localhost:8000/docs

## Project Structure

```
roadmap.md          Release plan (v0.1 → v2.0)
docs/
  design/             UX & UI design decisions, layout, colour scheme
  architecture/       System design, DevSecOps pipeline, testing strategy
  requirements/       PRD, functional, non-functional requirements, data model
features/
  F-001-integrations/
  F-002-personal-tasks/
  F-003-recurring-checklists/
  F-004-unified-dashboard/
  F-005-authentication/
  F-006-settings/
  F-007-write-back/
AGENT_todo.md       Active agent tasks
AGENT_done.md       Completed agent tasks
Intent.md           Project vision and goals
```

## Features

| ID | Feature |
|---|---|
| F-001 | Third-party integrations (GitHub, GitLab, Azure DevOps, Microsoft Planner, Jira, Trello, Linear, Asana, Monday.com, Notion, ClickUp, Shortcut) |
| F-002 | Personal task management (ad-hoc, learning, 1:1 follow-ups) |
| F-003 | Recurring checklists (daily / weekly / monthly / quarterly / annual) |
| F-004 | Unified dashboard |
| F-005 | Authentication & user management (email/password + Google/GitHub OAuth) |
| F-006 | Settings & integration configuration |
| F-007 | Work item write-back — comments, status, due date (Phase 2) |

## Roadmap

- **Phase 1** — Personal use, single-user, self-hosted Docker Compose
- **Phase 2** — Team use, multi-user, shared workspace
- **Phase 3** — Public SaaS, multi-tenant

