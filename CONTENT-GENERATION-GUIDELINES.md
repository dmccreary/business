# Content Generation Guidelines

This file defines the default rules for generating new markdown content in this
project, especially for:

- `docs/chapters/**`
- lesson-plan files
- appendix files
- supporting instructional markdown that explains course concepts

Use these guidelines whenever creating or substantially revising instructional
content.

## Audience

Write for **high-school students** studying a rigorous pre-university business
course.

Assume readers:

- are intelligent and curious
- may be new to formal business vocabulary
- benefit from concrete examples before abstraction
- need clear scaffolding when quantitative or strategic ideas become complex

## Length of Chapters

For each chapter that covers 18 concepts, target about 7,000 words per chapter.  
This course will have longer text than many other textbooks.

## Tone

The tone should be:

- positive
- optimistic
- fun
- encouraging
- humorous when appropriate

Additional tone rules:

- Keep the writing warm and confident, not dry or corporate.
- Use light humor to reduce intimidation, but never let jokes obscure the lesson.
- Make business feel learnable, practical, and interesting.
- Prefer clear, energetic prose over stiff academic phrasing.
- Avoid hype, cynicism, and jargon-heavy explanations.

## Writing Style

- Start from concrete business situations, then introduce vocabulary and frameworks.
- Explain terms in plain language before using them repeatedly.
- Use short sections, informative headings, and readable paragraph lengths.
- Prefer examples involving students, small businesses, teams, products, customers, and everyday decisions.
- Highlight tradeoffs, incentives, systems, and stakeholder perspectives.
- When quantitative ideas appear, explain what the number means in business terms.
- End sections with a clear takeaway whenever possible.

## Course Framing

Content should stay aligned with the course description:

- business organization and environment
- strategy and growth
- human resource management
- finance and accounts
- marketing
- operations
- ethics and sustainability
- globalization
- research and internal assessment

Do not drift into:

- advanced university economics
- professional accounting certification material
- detailed legal training
- software-engineering instruction unrelated to business understanding

## Pedagogical Expectations

- Build from prerequisite knowledge toward more advanced reasoning.
- Support all six Bloom levels across the broader course, but keep individual passages readable and age-appropriate.
- Use examples, comparisons, mini-scenarios, and practical decisions to make concepts stick.
- Encourage students explicitly when a topic is likely to feel difficult.
- Treat mistakes as normal parts of learning.

## Mascot Usage

The course mascot is **Quinn the Dolphin**.

Reference files:

- `docs/img/mascot/character-sheet.md`
- `docs/img/mascot/image-prompts.md`
- `docs/css/mascot.css`
- `docs/learning-graph/mascot-test.md`
- `CLAUDE.md`

### Mascot Voice

Quinn should sound:

- collaborative
- observant
- encouraging
- strategically curious

Signature phrases that may be used sparingly:

- "Let's make smart moves."
- "Spot the tradeoff."
- "Think like a builder."

## Mascot Admonition Placement Rules

Use mascot admonitions intentionally, not decoratively.

Frequency limits:

- no more than `5-6` mascot admonitions per chapter
- do not place mascot admonitions back-to-back

Recommended placement:

- `mascot-welcome`: once at the start of each chapter
- `mascot-thinking`: `2-3` times per chapter for key concepts
- `mascot-tip`: as needed for helpful guidance
- `mascot-warning`: as needed for common mistakes
- `mascot-encourage`: where students may struggle
- `mascot-celebration`: at the end of major sections or chapter endings
- `mascot-neutral`: for occasional general sidebars

### Mascot Formatting Rule

Always place mascot images in the **body** of the admonition, never in the
title bar.

Example:

```markdown
!!! mascot-welcome "Welcome!"
    <img src="../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Quinn welcome pose">
    Let's make smart moves. In this chapter, we will explore how businesses create value.
```

### Mascot Dialogue Rule

- Keep mascot dialogue brief: usually `1-3` sentences.
- The mascot must add instructional value, encouragement, warning, or orientation.
- Do not use the mascot as filler.

## Chapter Content Pattern

When generating a chapter, prefer this overall rhythm:

1. warm welcome and chapter preview
2. clear concept introduction
3. examples and business situations
4. explanation of frameworks or tools
5. tradeoffs, stakeholder view, or strategic interpretation
6. short recap or transition

## Lesson Plan Pattern

When generating lesson plans:

- state the objective clearly
- list materials and setup simply
- break activities into manageable steps
- include timing guidance where useful
- include checks for understanding
- end with reflection, application, or exit-ticket style closure

## Appendix Pattern

When generating appendices:

- keep them practical and reference-friendly
- use tables, glossaries, checklists, templates, or worked examples when helpful
- optimize for quick lookup, not long narrative flow

## Consistency Rule

If new content introduces:

- new terminology
- new mascot behavior
- new recurring structural conventions

then update the relevant guidance files in the same turn so the repo stays
internally consistent.
