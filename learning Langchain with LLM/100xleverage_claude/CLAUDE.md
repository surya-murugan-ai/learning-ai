# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

SEO Pages Factory - An autonomous system for creating, reviewing, storing, and publishing SEO-friendly pages based on user-demanded topics.

**Workflow**: User gives topic , description and data points -> AI generates content � user previews page � user edits � publish with SSR for search engine indexing.

**Core Goal**: Autonomous end-to-end management of SEO page lifecycle - from content creation to search engine accessibility.

## Current State

Early-stage repository with no codebase yet. Only README.md exists. The .agent directory contains empty placeholder directories (SOP, Systems, Tasks).

## Key Architectural Requirements

- **SSR (Server-Side Rendering)**: Required for search engine indexing of published pages
- **AI Content Generation**: Integration needed for autonomous page content creation
- **Content Management**: System to store, version, and manage page content
- **Preview System**: Allow users to review AI-generated content before publishing
- **Publishing Pipeline**: Autonomous workflow from creation to SEO-friendly deployment

## Development Setup

No build system or dependencies configured yet. Stack and tooling decisions pending.


## Plan & Review

### Before starting work
- Always in plan mode to make a plan
- After get the plan, make sure you Write the plan to .claude/tasks/TASK_NAME.md.
- The plan should be a detailed implementation plan and the reasoning behind them, as well as tasks broken down.
- If the task require external knowledge or certain package, also research to get latest knowledge (Use Task tool for research)
- Don't over plan it, always think MVP.
- Once you write the plan, firstly ask me to review it. Do not continue until I approve the plan.

### While implementing
- You should update the plan as you work.
- After you complete tasks in the plan, you should update and append detailed descriptions of the changes you made, so following tasks can be easily hand over to other engineers.


# Docs
.agent
- Tasks: PRD & implementation plan for each feature
- System: Document the current state of the system (project structure, tech stack, integration points, 
  database schema, and core functionalities such as agent architecture, LLM layer, etc.)
- SOP: Best practices of execute certain tasks (e.g. how to add a schema migration, how to add a new 
  page route, etc.)
- README.md: an index of all the documentations we have so people know what & where to look for things
