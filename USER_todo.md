# User Todo

Tasks and actions that require human input or manual work — not for AI agents.

---

## Design

| ID     | Title                                                                 | Notes                                              |
| ------ | --------------------------------------------------------------------- | -------------------------------------------------- |
| UT-001 | Create Penpot wireframes — Today, All Work, Tasks, Checklists views   | Linked to T-025. Penpot is self-hosted or penpot.app |

---

## Credentials & Secrets

| ID     | Title                                                                 | Notes                                              |
| ------ | --------------------------------------------------------------------- | -------------------------------------------------- |
| UT-002 | Rotate `SECRET_KEY` and `ENCRYPTION_KEY` before any non-local deploy | Generate with: `openssl rand -hex 32`              |

---

## Accounts & Access

| ID     | Title                                                                 | Notes                                              |
| ------ | --------------------------------------------------------------------- | -------------------------------------------------- |
| UT-003 | Create GitHub repository and push initial branch                      | Branch: `feature/initial-build`                    |
| UT-004 | Set up GitHub Actions secrets for CI pipeline (T-026)                 | Needed once T-026 is built                         |
