# Changelog

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [1.0.0] - 2026-10-14

### Added
- Initial FastAPI backend with modular structure (app/, api/, core/, models/, services/)
- React + TypeScript + Vite frontend with dashboard, skill detail, settings pages
- OIDC authentication via Keycloak with PKCE, state, nonce validation
- Backend-managed sessions with HttpOnly SameSite cookies
- Role-based access control (viewer, operator, admin)
- SQLite/PostgreSQL persistence with SQLAlchemy async
- Health and readiness endpoints
- Docker Compose with Keycloak, PostgreSQL, backend, frontend
- CI/CD workflow with backend tests, frontend build/test, Docker builds
- Demo mode for local development (explicitly disabled in production)
- Skill, Installation, and LockfileEntry data models
- Portfolio.json with schema v1 metadata

### Security
- CSRF protection via double-submit cookie pattern
- Secure session cookie configuration
- Input validation via Pydantic models
- Redacted error messages
- No tokens in localStorage

### Infrastructure
- Non-root Docker users
- Healthchecks for all services
- .env.example with documented variables
- .gitignore excluding secrets, dependencies, build artifacts

## [1.1.0] - 2026-10-30

### Added
- GitHub skill discovery with sparse checkout (--filter=blob:none)
- SKILL.md parsing with frontmatter extraction (name, description, version, author, license, tags)
- Skill discovery endpoint: POST /api/skills/discover with GitHub repo URL
- Skill listing endpoint: GET /api/skills with pagination and filtering
- Skill detail endpoint: GET /api/skills/{id}
- Search endpoint: GET /api/skills/search?q=...
- Skills persisted to database with content hash for change detection
- Frontend: Discover page to enter GitHub repo URL and trigger discovery
- Frontend: Skills list page with search, filter, pagination
- Frontend: Skill detail page showing parsed metadata and README
- SkillSearch component with debounced input
- Pagination component for skills listing
- Navigation links for Skills and Discover pages

### Fixed
- TypeScript build errors in SkillSearch component
- Select onChange handlers in SkillsListPage
- UserInfo type missing subject field in SettingsPage

### Infrastructure
- Added Select, Pagination, Badge, Button, Card, Input components to ui.tsx

## [1.2.0] - 2026-11-20

### Added
- Skill installation API endpoints (POST /api/installations, GET /api/installations, DELETE /api/installations/{id})
- Installation model integration with skill status tracking
- Frontend install/uninstall buttons on skill cards (ready for backend integration)

### Planned
- Skills-lock.json management with hash verification
- `npx prism install` / `ci` commands
- Skill update command with hash comparison
- AI/ML evaluation engine for skill quality scoring
- Security analysis (advisory, labeled)

### Known Issues
- Demo mode credentials are predictable (mitigated: disabled in production)
- SQLite not suitable for concurrent production (use PostgreSQL)
- No rate limiting (add via reverse proxy)
- Audit logging minimal

## [1.3.0] - 2026-11-25

### Added
- GitHub skill discovery with sparse checkout (--filter=blob:none)
- SKILL.md parsing with frontmatter extraction (name, description, version, author, license, tags)
- Skill discovery endpoint: POST /api/skills/discover with GitHub repo URL
- Skill listing endpoint: GET /api/skills with pagination and filtering
- Skill detail endpoint: GET /api/skills/{id}
- Search endpoint: GET /api/skills/search?q=...
- Skills persisted to database with content hash for change detection
- Frontend: Discover page to enter GitHub repo URL and trigger discovery
- Frontend: Skills list page with search, filter, pagination
- Frontend: Skill detail page showing parsed metadata and README

### Infrastructure
- Sparse checkout implementation with --filter=blob:none
- Skill parser with frontmatter extraction

## [1.4.0] - 2026-11-26

### Added
- GitHub skill discovery with sparse checkout (--filter=blob:none)
- SKILL.md parsing with frontmatter extraction (name, description, version, author, license, tags)
- Skill discovery endpoint: POST /api/skills/discover with GitHub repo URL
- Skill listing endpoint: GET /api/skills with pagination and filtering
- Skill detail endpoint: GET /api/skills/{id}
- Search endpoint: GET /api/skills/search?q=...
- Skills persisted to database with content hash for change detection
- Frontend: Discover page to enter GitHub repo URL and trigger discovery
- Frontend: Skills list page with search, filter, pagination
- Frontend: Skill detail page showing parsed metadata and README

### Infrastructure
- Sparse checkout implementation with --filter=blob:none
- Skill parser with frontmatter extraction

## [1.5.0] - 2026-11-27

### Added
- Skill installation endpoint: POST /api/installations
- Skill listing endpoint: GET /api/installations
- Uninstall endpoint: DELETE /api/installations/{id}
- Skills-lock.json management with hash verification
- Hash verification on installation

### Changed
- backend/app/api/installations.py: Added lockfile update logic after installation
- backend/app/core/lockfile.py: New utility module for skills-lock.json management


## [1.7.0] - 2026-12-02

### Added
- Test suite: tests/test_installations.py with 7 tests covering installation API endpoints
- Skills-lock.json hash verification on installation/reactivation

### Fixed
- backend/app/api/installations.py: Added missing `import os` to fix NameError
- tests/test_installations.py: New test file for installation API endpoints

---
## [1.6.0] - 2026-11-27

### Added
- Full skill installation with lockfile support
- Lockfile hash verification on install/reactivate

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
