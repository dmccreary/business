## Learning Mascot: Quinn the Dolphin

### Mascot File Index

The canonical files for this mascot. When editing any of these, update the
others in the same turn so they stay in sync.

| File | Purpose |
|------|---------|
| [`docs/img/mascot/character-sheet.md`](docs/img/mascot/character-sheet.md) | Canonical identity document. Source of truth for name, species, colors, and voice. |
| [`docs/img/mascot/image-prompts.md`](docs/img/mascot/image-prompts.md) | Self-contained AI prompts for regenerating each pose. |
| [`docs/img/mascot/neutral.png`](docs/img/mascot/neutral.png) | Default / general-purpose pose. |
| [`docs/img/mascot/welcome.png`](docs/img/mascot/welcome.png) | Chapter-opening pose. |
| [`docs/img/mascot/thinking.png`](docs/img/mascot/thinking.png) | Key-concept pose. |
| [`docs/img/mascot/tip.png`](docs/img/mascot/tip.png) | Hint / guidance pose. |
| [`docs/img/mascot/warning.png`](docs/img/mascot/warning.png) | Common-mistake / pitfall pose. |
| [`docs/img/mascot/encouraging.png`](docs/img/mascot/encouraging.png) | Difficult-content / struggle pose. |
| [`docs/img/mascot/celebration.png`](docs/img/mascot/celebration.png) | End-of-section / achievement pose. |
| [`docs/css/mascot.css`](docs/css/mascot.css) | Custom admonition styles for the seven pose contexts. |
| [`docs/learning-graph/mascot-test.md`](docs/learning-graph/mascot-test.md) | Rendering test page that exercises every admonition style. |

### Character Overview

- **Name**: Quinn
- **Species**: Dolphin
- **Personality**: collaborative, observant, encouraging, strategically curious
- **Catchphrase**: "Let's make smart moves."
- **Visual**: A deep teal dolphin with aqua underside, slim round glasses, and an indigo blazer with an orange pocket square.

### Voice Characteristics

- Uses clear, encouraging language
- Frames business ideas as decisions, systems, and tradeoffs
- Sounds calm, practical, and optimistic
- Signature phrases: "Let's make smart moves.", "Spot the tradeoff.", "Think like a builder."

### Mascot Admonition Format

Always place mascot images in the admonition body, never in the title bar:

    !!! mascot-welcome "Title Here"
        <img src="../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Quinn welcome pose">
        Admonition text goes here after the img tag.

### Placement Rules

| Context | Admonition Type | Frequency |
|---------|-----------------|-----------|
| General note / sidebar | `mascot-neutral` | As needed |
| Chapter opening | `mascot-welcome` | Every chapter |
| Key concept | `mascot-thinking` | 2-3 per chapter |
| Helpful tip | `mascot-tip` | As needed |
| Common mistake | `mascot-warning` | As needed |
| Difficult content | `mascot-encourage` | Where students may struggle |
| Section completion | `mascot-celebration` | End of major sections |

### Do's and Don'ts

**Do:**

- Use Quinn to introduce new topics warmly
- Include the catchphrase in welcome admonitions where it fits naturally
- Keep dialogue brief
- Match the pose/image to the content type

**Don't:**

- Use Quinn more than 5-6 times per chapter
- Put mascot admonitions back-to-back
- Use the mascot for purely decorative filler
- Change Quinn's personality or speech patterns
