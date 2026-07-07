# Git Workflow

## Overview

This project uses the following Git workflow:

- `main` contains stable and production-ready code.
- `dev` is the integration branch where validated developments are merged.
- Each new feature or functionality is developed in its own dedicated branch created from `dev`.
- Once a feature is fully developed and tested, it is merged back into `dev`.
- When all planned features are validated in `dev`, the branch is merged into `main` for release.

---

# Branch Structure

```text
main
 │
 └── dev
      │
      ├── dev/feature-1
      ├── dev/feature-2
      ├── dev/feature-3
      └── ...
```

---

# Branch Roles

## main

The `main` branch contains only stable and validated code.

### Rules

- Production-ready code only.
- No direct development.
- No direct commits.
- Updated only through merges from `dev`.

---

## dev

The `dev` branch serves as the integration branch.

### Purpose

- Centralize validated developments.
- Perform integration testing.
- Prepare future releases.

### Rules

- Developers do not work directly on `dev`.
- Features are merged into `dev` only after validation.

---

## Feature Branches

Every new functionality must be developed in a dedicated branch created from `dev`.

### Naming Convention

```text
dev/<feature-name>
```

### Examples

```text
dev/login
dev/customer-search
dev/data-export
dev/report-generation
```

Each branch must contain only the code related to its specific functionality.

---

# Development Workflow

## Step 1 - Create a Feature Branch

Always start from the latest version of `dev`.

```bash
git checkout dev
git pull origin dev
```

Create the feature branch:

```bash
git checkout -b dev/my-feature
```

Example:

```bash
git checkout -b dev/customer-search
```

---

## Step 2 - Develop the Feature

Implement the required functionality inside the feature branch.

Commit regularly:

```bash
git add .
git commit -m "Implement customer search feature"
```

Push the branch:

```bash
git push origin dev/customer-search
```

---

## Step 3 - Validate the Feature

Before merging, ensure that:

- The code compiles successfully.
- Unit tests pass.
- Functional tests pass.
- Code review has been completed.
- The feature behaves as expected.

---

## Step 4 - Merge into Dev

Once the functionality is fully operational and validated, merge it into `dev`.

```text
dev/customer-search
         ↓
        dev
```

Example:

```bash
git checkout dev
git pull origin dev
git merge dev/customer-search
git push origin dev
```

Or create a Pull Request / Merge Request:

```text
Source : dev/customer-search
Target : dev
```

---

## Step 5 - Repeat for Every Feature

Each new functionality follows the same process.

Example:

```text
dev/login
      ↓
     dev

dev/data-export
      ↓
     dev

dev/report-generation
      ↓
     dev
```

The `dev` branch progressively accumulates all validated functionalities.

---

## Step 6 - Release to Main

Once all planned functionalities are validated in `dev`:

```text
dev
 ↓
main
```

Merge `dev` into `main`.

```bash
git checkout main
git pull origin main
git merge dev
git push origin main
```

Or through a Pull Request:

```text
Source : dev
Target : main
```

---

# Complete Workflow Example

```text
main
 │
 └── dev
      │
      └── dev/customer-search
```

### Development

```bash
git checkout -b dev/customer-search
```

Develop, test, and commit:

```bash
git add .
git commit -m "Add customer search"
git push origin dev/customer-search
```

### Integration

```text
dev/customer-search
         ↓
        dev
```

### Release

```text
dev
 ↓
main
```

---

# Workflow Rules

- Never commit directly to `main`.
- Never develop directly on `dev`.
- One functionality = one branch.
- Create feature branches from `dev`.
- Merge feature branches into `dev` only after successful testing.
- Merge `dev` into `main` only when preparing a stable release.
- Delete feature branches after merge when they are no longer needed.

---

# Visual Summary

```text
                 ┌─────────────────┐
                 │      main       │
                 │ Stable Release  │
                 └────────┬────────┘
                          ▲
                          │
                    Merge Release
                          │
                 ┌────────┴────────┐
                 │       dev       │
                 │ Integration     │
                 └────────┬────────┘
                          ▲
       ┌──────────────────┼──────────────────┐
       │                  │                  │
       │                  │                  │
┌──────┴──────┐   ┌───────┴───────┐   ┌──────┴──────┐
│ dev/login   │   │ dev/export    │   │ dev/report  │
└─────────────┘   └───────────────┘   └─────────────┘

        Develop → Test → Merge to dev → Release to main
```
