# Team GitHub Workflow

## Branching Strategy

* Main branch contains releasable code only.
* Feature branches follow feature/[description] naming.
* Branches are deleted after merge.

## Commit Message Convention

Types used:

* feat
* fix
* docs
* refactor
* chore

Format:
[type]: [description]

Why:
Provides clear project history and supports automated changelog generation.

## Pull Request Review Process

* Every PR requires at least one approval before merge.
* Code review focuses on correctness, clarity, data integrity, and test coverage.
* Commit messages are reviewed as part of code review.

## GitHub Issue Tracking

* Every feature or fix starts with an issue.
* Issues contain titles, descriptions, labels, and assignees.
* Issues are closed automatically when the related PR is merged.
Workflow reviewed for team collaboration.