# CLAUDE.md - AI Assistant Guide for Harashi

> **Document Version:** 1.0.0
> **Last Updated:** 2026-01-19
> **Repository:** harashiii/harashi

This document provides comprehensive guidance for AI assistants (particularly Claude) working on this codebase. It covers project structure, development workflows, coding conventions, and best practices.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Repository Structure](#repository-structure)
3. [Development Environment](#development-environment)
4. [Code Architecture](#code-architecture)
5. [Development Workflows](#development-workflows)
6. [Coding Conventions](#coding-conventions)
7. [Testing Strategy](#testing-strategy)
8. [Git Workflow](#git-workflow)
9. [AI Assistant Guidelines](#ai-assistant-guidelines)
10. [Common Tasks](#common-tasks)
11. [Troubleshooting](#troubleshooting)

---

## Project Overview

### About Harashi

**Status:** ✅ Initial Implementation Complete

Harashi is an automated invoice processing system that extracts data from PDF invoices and automatically populates Google Sheets. The system uses Claude API for intelligent OCR and data extraction, making it highly accurate for Japanese invoices.

### Project Goals

1. **Automated Data Entry**: Eliminate manual data entry from PDF invoices
2. **High Accuracy**: Use AI (Claude API) for accurate extraction of Japanese text
3. **Easy Integration**: Simple web interface for quick adoption
4. **Flexible Output**: Directly integrate with Google Sheets for easy data management

### Technology Stack

**Backend:**
- **Language:** Python 3.11+
- **Framework:** FastAPI - Modern, fast web framework for APIs
- **AI/OCR:** Anthropic Claude API - AI-powered invoice data extraction
- **Google Integration:** Google Sheets API - Direct spreadsheet manipulation
- **PDF Processing:** pdf2image, PyPDF2 - PDF to image conversion and parsing

**Frontend:**
- **Framework:** Next.js 14 - React-based web framework
- **Language:** TypeScript - Type-safe JavaScript
- **Styling:** Tailwind CSS - Utility-first CSS framework
- **API Client:** Axios - HTTP client for API communication

---

## Repository Structure

```
harashi/
├── backend/                      # Python FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application entry point
│   │   ├── api/                 # API endpoints
│   │   │   ├── __init__.py
│   │   │   ├── health.py        # Health check endpoints
│   │   │   └── invoice.py       # Invoice processing endpoints
│   │   ├── services/            # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── pdf_parser.py    # PDF parsing with Claude API
│   │   │   └── sheets_service.py # Google Sheets integration
│   │   ├── models/              # Pydantic data models
│   │   │   ├── __init__.py
│   │   │   └── invoice.py       # Invoice data models
│   │   └── utils/               # Utility functions
│   │       └── __init__.py
│   ├── requirements.txt         # Python dependencies
│   └── .env.example             # Environment variables template
│
├── frontend/                     # Next.js frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx         # Main application page
│   │   │   ├── layout.tsx       # Root layout
│   │   │   └── globals.css      # Global styles
│   │   ├── components/          # React components (future)
│   │   └── lib/
│   │       ├── api.ts           # API client functions
│   │       └── types.ts         # TypeScript type definitions
│   ├── package.json             # Node.js dependencies
│   ├── tsconfig.json            # TypeScript configuration
│   ├── next.config.js           # Next.js configuration
│   ├── tailwind.config.js       # Tailwind CSS configuration
│   ├── postcss.config.js        # PostCSS configuration
│   └── .env.local.example       # Environment variables template
│
├── docs/                         # Documentation
├── scripts/                      # Utility scripts
├── .gitignore                   # Git ignore rules
├── README.md                    # Project documentation
└── CLAUDE.md                    # This file - AI assistant guide
```

---

## Development Environment

### Prerequisites

- **Python 3.11+** - Backend runtime
- **Node.js 18+** - Frontend development
- **npm or yarn** - Node package manager
- **Poppler** - PDF processing library
  - Ubuntu/Debian: `sudo apt-get install poppler-utils`
  - macOS: `brew install poppler`
  - Windows: Download from [poppler-windows](https://github.com/oschwartz10612/poppler-windows/releases/)
- **Google Cloud Account** - For Google Sheets API
- **Anthropic API Key** - For Claude API

### Setup Instructions

See detailed setup instructions in [README.md](README.md).

#### Quick Start

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd harashi
   ```

2. **Backend setup:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Frontend setup:**
   ```bash
   cd frontend
   npm install
   cp .env.local.example .env.local
   # Edit .env.local with your configuration
   ```

4. **Run development servers:**
   ```bash
   # Terminal 1 - Backend
   cd backend
   uvicorn app.main:app --reload

   # Terminal 2 - Frontend
   cd frontend
   npm run dev
   ```

### Development Tools

**Recommended IDE:**
- VS Code with extensions:
  - Python
  - Pylance
  - ESLint
  - Prettier
  - Tailwind CSS IntelliSense

**Code Quality:**
- **Backend:** black, isort, flake8
- **Frontend:** ESLint, Prettier

---

## Code Architecture

### Design Principles

When developing this project, follow these core principles:

1. **Simplicity First:** Keep code simple and readable. Avoid over-engineering.
2. **Modularity:** Write modular, reusable components with clear responsibilities.
3. **Type Safety:** Use strong typing where available to catch errors early.
4. **Error Handling:** Handle errors gracefully with clear error messages.
5. **Documentation:** Document complex logic and public APIs.
6. **Testing:** Write tests for critical functionality.

### Architectural Patterns

_Patterns will be defined as the codebase develops._

Potential patterns to consider:
- **Layered Architecture:** Separate concerns (presentation, business logic, data)
- **Dependency Injection:** For better testability and flexibility
- **Repository Pattern:** For data access abstraction
- **Factory Pattern:** For object creation
- **Observer Pattern:** For event handling

---

## Development Workflows

### Feature Development

1. **Create a feature branch:**
   ```bash
   git checkout -b feature/description
   ```

2. **Implement the feature:**
   - Write code following conventions
   - Add tests for new functionality
   - Update documentation as needed

3. **Test locally:**
   - Run unit tests
   - Run integration tests
   - Manual testing

4. **Commit and push:**
   ```bash
   git add .
   git commit -m "feat: descriptive message"
   git push -u origin feature/description
   ```

5. **Create pull request:**
   - Describe changes clearly
   - Reference related issues
   - Request review

### Bug Fixes

1. **Create a bugfix branch:**
   ```bash
   git checkout -b fix/issue-description
   ```

2. **Fix the bug:**
   - Identify root cause
   - Implement fix
   - Add regression test

3. **Test thoroughly:**
   - Verify fix works
   - Ensure no new bugs introduced
   - Run full test suite

4. **Commit and push:**
   ```bash
   git commit -m "fix: description of fix"
   git push -u origin fix/issue-description
   ```

---

## Coding Conventions

### General Principles

1. **Readability:** Code should be self-documenting where possible
2. **Consistency:** Follow established patterns in the codebase
3. **Comments:** Use comments for "why" not "what"
4. **Naming:** Use clear, descriptive names
5. **Functions:** Keep functions small and focused on one task

### Naming Conventions

_To be defined based on chosen language._

General guidelines:
- **Variables/Functions:** Use camelCase or snake_case consistently
- **Classes:** Use PascalCase
- **Constants:** Use UPPER_SNAKE_CASE
- **Files:** Use kebab-case or consistent with language conventions
- **Boolean variables:** Use is/has/should prefixes (e.g., `isActive`, `hasPermission`)

### Code Style

_Style guide will be defined based on language choice._

Use automated formatters where possible:
- **JavaScript/TypeScript:** Prettier, ESLint
- **Python:** Black, Pylint, Flake8
- **Go:** gofmt, golangci-lint
- **Rust:** rustfmt, clippy

### File Organization

Each file should:
- Have a single, clear responsibility
- Be reasonably sized (< 500 lines ideally)
- Include necessary imports at the top
- Export public interfaces explicitly

---

## Testing Strategy

### Testing Philosophy

- **Write tests for critical paths:** Focus on core business logic
- **Test edge cases:** Consider boundary conditions and error states
- **Keep tests simple:** Tests should be easy to understand
- **Fast feedback:** Tests should run quickly
- **Independence:** Tests should not depend on each other

### Test Types

1. **Unit Tests:**
   - Test individual functions/methods in isolation
   - Mock external dependencies
   - Fast execution

2. **Integration Tests:**
   - Test interaction between components
   - Use real or test implementations of dependencies
   - Verify data flow

3. **End-to-End Tests:**
   - Test complete user workflows
   - Run against full system
   - Slower but comprehensive

### Test Organization

```
tests/
├── unit/           # Unit tests mirror src/ structure
├── integration/    # Integration tests
└── e2e/           # End-to-end tests
```

### Running Tests

_Commands will be added based on testing framework._

```bash
# Run all tests
# Command TBD

# Run specific test suite
# Command TBD

# Run with coverage
# Command TBD
```

---

## Git Workflow

### Branch Strategy

- **main/master:** Production-ready code
- **develop:** Integration branch for features (if using Git Flow)
- **feature/*:** New features
- **fix/*:** Bug fixes
- **hotfix/*:** Urgent production fixes
- **chore/*:** Maintenance tasks
- **docs/*:** Documentation updates

### Commit Message Format

Follow Conventional Commits specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, no logic change)
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `test`: Adding or updating tests
- `chore`: Maintenance tasks
- `ci`: CI/CD changes

**Examples:**
```
feat(auth): add OAuth2 authentication

Implement OAuth2 flow with support for Google and GitHub providers.
Includes token refresh mechanism and secure storage.

Closes #123
```

```
fix(api): handle null response in user endpoint

Add null check before accessing response data to prevent crashes.

Fixes #456
```

### Pull Request Guidelines

1. **Title:** Clear, descriptive, follows commit conventions
2. **Description:**
   - Summary of changes
   - Why the change is needed
   - How it solves the problem
   - Any breaking changes
3. **Testing:** Describe how changes were tested
4. **Screenshots:** Include for UI changes
5. **Checklist:**
   - [ ] Tests pass
   - [ ] Documentation updated
   - [ ] No breaking changes (or documented)
   - [ ] Code reviewed

---

## AI Assistant Guidelines

### General Approach

When working as an AI assistant on this codebase:

1. **Read Before Writing:**
   - Always read existing files before modifying them
   - Understand the current implementation
   - Follow existing patterns and conventions

2. **Minimal Changes:**
   - Make only necessary changes
   - Avoid refactoring unrelated code
   - Don't add features that weren't requested

3. **Maintain Consistency:**
   - Follow existing code style
   - Use similar naming patterns
   - Match the project's architectural style

4. **Test Your Changes:**
   - Run tests after making changes
   - Add tests for new functionality
   - Verify no regressions introduced

5. **Document Clearly:**
   - Update documentation when behavior changes
   - Add comments for complex logic
   - Keep CLAUDE.md up to date

### Task Planning

For complex tasks:

1. **Use TodoWrite tool:**
   - Break down task into steps
   - Track progress
   - Mark tasks complete as you go

2. **Ask Questions:**
   - Use AskUserQuestion when clarification needed
   - Validate assumptions
   - Present options for decisions

3. **Incremental Progress:**
   - Complete one task at a time
   - Test after each significant change
   - Commit logical units of work

### File Operations

- **Read:** Use Read tool for specific files
- **Search:** Use Grep for code search, Glob for file patterns
- **Edit:** Use Edit tool for surgical changes
- **Write:** Use Write only for new files (prefer Edit for existing files)
- **Avoid:** Don't use bash commands for file operations

### Git Operations

When committing:

1. **Stage relevant files:**
   ```bash
   git add <files>
   ```

2. **Review changes:**
   ```bash
   git diff --staged
   git status
   ```

3. **Commit with message:**
   ```bash
   git commit -m "$(cat <<'EOF'
   type(scope): subject

   Detailed description if needed.
   EOF
   )"
   ```

4. **Push to branch:**
   ```bash
   git push -u origin <branch-name>
   ```

**Important:** Branch names must start with `claude/` for Claude-created branches.

### Security Considerations

- **Never commit secrets:** Check for API keys, passwords, tokens
- **Validate input:** Always validate user input
- **Sanitize output:** Prevent XSS, SQL injection, command injection
- **Use secure defaults:** Prefer secure configurations
- **Dependencies:** Keep dependencies updated, avoid known vulnerabilities

### Error Handling

- **Graceful degradation:** Handle errors without crashing
- **Clear messages:** Provide helpful error messages
- **Logging:** Log errors with context
- **Recovery:** Provide recovery mechanisms where possible

---

## Common Tasks

### Adding a New Feature

1. **Create feature branch:**
   ```bash
   git checkout -b feature/feature-name
   ```

2. **Implement feature:**
   - Add source code
   - Add tests
   - Update documentation

3. **Test thoroughly:**
   - Run unit tests
   - Run integration tests
   - Manual verification

4. **Commit and push:**
   ```bash
   git add .
   git commit -m "feat: add feature description"
   git push -u origin feature/feature-name
   ```

### Fixing a Bug

1. **Reproduce the bug:**
   - Create a test that demonstrates the bug
   - Verify the bug exists

2. **Fix the bug:**
   - Implement the fix
   - Ensure test now passes

3. **Verify no regression:**
   - Run full test suite
   - Test related functionality

4. **Commit:**
   ```bash
   git commit -m "fix: description of bug fix"
   ```

### Refactoring Code

1. **Ensure tests exist:**
   - Add tests if needed for code being refactored

2. **Make incremental changes:**
   - Small, logical steps
   - Keep tests passing

3. **Verify behavior unchanged:**
   - Run tests after each change
   - Compare outputs

4. **Commit:**
   ```bash
   git commit -m "refactor: description of refactoring"
   ```

### Updating Dependencies

1. **Check for updates:**
   ```bash
   # Command depends on package manager
   ```

2. **Update dependencies:**
   ```bash
   # Update command
   ```

3. **Test thoroughly:**
   - Run all tests
   - Check for breaking changes
   - Test critical paths

4. **Commit:**
   ```bash
   git commit -m "chore: update dependencies"
   ```

---

## Troubleshooting

### Common Issues

_This section will be populated with common issues and solutions as they're encountered._

### Debugging Strategies

1. **Reproduce consistently:** Ensure bug is reproducible
2. **Isolate the issue:** Narrow down to specific component/function
3. **Check logs:** Review error messages and stack traces
4. **Use debugger:** Step through code execution
5. **Add logging:** Insert strategic log statements
6. **Test incrementally:** Comment out code to find problem area

### Getting Help

When stuck:

1. **Search documentation:** Check project docs and dependencies
2. **Review similar code:** Look at similar implementations
3. **Check issue tracker:** See if issue already reported
4. **Ask questions:** Use AskUserQuestion to clarify requirements
5. **Provide context:** When asking for help, include:
   - What you're trying to do
   - What you've tried
   - Error messages
   - Relevant code snippets

---

## Maintenance Notes

### Updating This Document

This document should be updated whenever:

- **Project structure changes:** New directories, major reorganization
- **New patterns adopted:** Architectural decisions, coding conventions
- **Workflows change:** Development process updates
- **New tools added:** Build tools, testing frameworks, dependencies
- **Common issues discovered:** Add to troubleshooting section

### Document Ownership

This document is maintained collaboratively by the development team and AI assistants working on the project.

**Principles:**
- Keep it accurate and up-to-date
- Make it comprehensive but concise
- Include examples where helpful
- Remove outdated information

---

## Appendix

### Useful Commands Quick Reference

_To be populated based on project setup._

### Key Files Reference

_To be populated as project develops._

### External Resources

_Links to relevant documentation, tutorials, and resources._

---

## Changelog

### Version 1.1.0 (2026-01-19)
- ✅ **Project Implementation Complete**
- Implemented full-stack invoice processing system
- Backend: Python FastAPI with Claude API integration
- Frontend: Next.js web application with TypeScript
- Google Sheets API integration for data output
- Comprehensive documentation (README.md, CLAUDE.md)
- Project structure and setup complete

### Version 1.0.0 (2026-01-19)
- Initial CLAUDE.md creation
- Established document structure
- Defined guidelines and conventions
- Created comprehensive template for future updates

---

**Note to AI Assistants:** This is a living document. As you work on the project and discover patterns, conventions, or important information, please update this document to help future AI assistants (and human developers) work more effectively with this codebase.
