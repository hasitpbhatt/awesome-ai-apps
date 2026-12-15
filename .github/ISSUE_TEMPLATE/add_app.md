---
name: App submission
description: Propose a new AI app for the awesome-ai-apps list
title: "[App] <App Name>"
labels: ["app submission"]
assignees: []
body:
  - type: markdown
    attributes:
      value: |
        Thanks for contributing. Check the README first — the app must not already be listed, and every entry must be a verified, one-line description placed alphabetically in one of the 11 categories. Please star the repository before submitting (required before merge, per CONTRIBUTING.md), and disclose any affiliation with the app.
  - type: input
    id: app-name
    attributes:
      label: App name
      description: Exact name as it should appear in the list.
      placeholder: e.g. ChatGPT
    validations:
      required: true
  - type: input
    id: app-url
    attributes:
      label: Official link
      description: Official website or primary repository URL (no affiliate or referral links).
      placeholder: https://example.com
    validations:
      required: true
  - type: input
    id: description
    attributes:
      label: One-line description
      description: A single factual sentence, matching the tone of existing entries (see README).
      placeholder: e.g. Does X for Y with feature Z.
    validations:
      required: true
  - type: dropdown
    id: category
    attributes:
      label: Category
      description: The category this app best fits (see README Contents).
      options:
        - AI Chatbots
        - AI Coding
        - AI Search & Research
        - AI Search Visibility
        - AI Writing
        - AI Image
        - AI Video
        - AI Audio & Voice
        - AI Productivity & Knowledge
        - AI Automation & Agents
        - Local & Open Source
    validations:
      required: true
  - type: textarea
    id: why
    attributes:
      label: Why does it stand out?
      description: Briefly explain what makes this app genuinely stand out vs. existing entries. This keeps the list lean — only apps that truly impress get included.
    validations:
      required: true
  - type: input
    id: affiliation
    attributes:
      label: Affiliation disclosure (required)
      description: Any affiliation with this app — e.g. "I built this", "I work at X" — or "None" if you have no affiliation.
      placeholder: e.g. I built this / I work at X / None
    validations:
      required: true
  - type: checkboxes
    id: checks
    attributes:
      label: Checklist
      options:
        - label: The app is not already listed in the README
          required: true
        - label: The link is verified and points to the official product
          required: true
        - label: The description is a single factual sentence (no hype or marketing copy)
          required: true
        - label: I have starred this repository (required before merge, per CONTRIBUTING.md)
          required: true
        - label: Any affiliation with this app is disclosed above (or "none")
          required: true
