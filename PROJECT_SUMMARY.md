# TaskFlow: project understanding

This document describes the repository at [`d2098403871d`](https://github.com/ANTOJERRIN/TaskFlow/tree/d2098403871d823426e3920860fecdba1d2f26d4). It is a source review inspired by the evidence-first approach in [REA](https://github.com/ANTOJERRIN/Reverse-engineer); the REA tool was not run. It describes the code inspected, not a live deployment or a complete audit.

## Problem and purpose

Provide an account-scoped task manager for organizing and completing work.

## Stack and responsibilities

- **Frontend:** React and TypeScript with Vite.
- **Backend:** Flask REST API and session authentication; an additional TypeScript server exists in the tree.
- **Data and database:** MySQL in local Docker setup; PostgreSQL in the Render configuration.

## Main workflow

Register or sign in → load account tasks → create, edit, prioritize, reorder, filter, complete or delete tasks → Flask persists account-scoped changes.

## Limits and open questions

The README identifies Flask as the active deployment path. Existing unassigned records are excluded; local MySQL and Render PostgreSQL data require separate migration.

Further investigation should trace additional paths and run relevant checks before treating this overview as exhaustive or relying on deployment behavior.

## Evidence inspected

- [`backend/app.py`](https://github.com/ANTOJERRIN/TaskFlow/blob/d2098403871d823426e3920860fecdba1d2f26d4/backend/app.py)
- [`backend/database.py`](https://github.com/ANTOJERRIN/TaskFlow/blob/d2098403871d823426e3920860fecdba1d2f26d4/backend/database.py)
- [`src/services/taskService.ts`](https://github.com/ANTOJERRIN/TaskFlow/blob/d2098403871d823426e3920860fecdba1d2f26d4/src/services/taskService.ts)
- [`README.md`](https://github.com/ANTOJERRIN/TaskFlow/blob/d2098403871d823426e3920860fecdba1d2f26d4/README.md)
