# 72-Skills Reference Catalog

**A tactical dashboard listing 72 design, system, utility, dev, and comm skills, each linked to its exact GitHub repository and a ready-to-paste install command.**

<p align="center">
  <img src="viz/hero_animation.gif" alt="Hero character-by-character reveal animation"/>
</p>

---

## What It Is

72-Skills Reference is a single-page, single-file HTML catalog that turns the sprawling Claude/Codebuff skills ecosystem into a fast, filterable, copy-paste-able index. Every entry links to its **exact GitHub repo** and ships with a **single install command** (`npx skills add ...`) plus a **single ready-to-paste prompt** for invoking the skill in conversation.

No frameworks. No build step. No backend. Open `index.html` in any browser.

---

## Live Catalog in Motion

<p align="center">
  <img src="viz/catalog_fadein.gif" alt="Catalog cards staggering into view"/>
</p>

The catalog cards fade in with a staggered animation as you scroll, exactly as in the live page. Each card shows the skill name, category badge, description, GitHub link, install command, and invocation prompt.

---

## At A Glance

| Metric | Value |
|---|---|
| Total skills | 72 |
| Pre-loaded into Codebuff | 10 |
| Categories | 5 (Design / System / Utility / Dev / Comm) |
| GitHub source repos | 9 (Community + Composio + Remotion + VideoDB + Leonxlnx taste-skill + nlevelbuilder + usenotra + majesticlabs + dauquangthanh) |
| File format | Single-file HTML (`skills_reference.html`) |
| Stack | Vanilla JS + HTML5 Canvas (particles) + CSS3 (sticky filter pill) |
| Typography | Geist + JetBrains Mono |
| Color system | Dawn blue (`#5B9BD5`) on tactical black (`#0A0A0A`) with phosphor white (`#EAEAEA`) |
| Easing | `cubic-bezier(0.32, 0.72, 0, 1)` throughout |

---

## Distribution by Category

<p align="center">
  <img src="viz/categories.png" alt="72 skills distribution by category"/>
</p>

| Category | Count | What it covers |
|---|---:|---|
| DESIGN (`d`) | 19 | Logos, icons, banners, brand kits, themes, generative images |
| SYSTEM (`s`) | 4 | Design systems, editorial structure |
| UTILITY (`u`) | 13 | Productivity, Git, files, scheduling, downloads |
| DEV (`v`) | 12 | Testing, API docs, MCP servers, code generation |
| COMM (`c`) | 4 | Internal comms, Slack GIFs, resumes |

---

## Top Source Repositories

<p align="center">
  <img src="viz/sources.png" alt="Top GitHub source repositories distributing skills"/>
</p>

---

## Page Architecture

<p align="center">
  <img src="viz/ascii_diagram.png" alt="ASCII architecture diagram"/>
</p>

The page is a vertical stack of five regions:

1. **Hero** — Tactical title with sequential char reveal animation (blur + slide-up).
2. **Controls** — Sticky glass filter pill (`backdrop-filter: blur(20px)`) with a search field and category chips.
3. **Stats bar** — Live counters for Total / Pre-loaded / Design / System / Utility / Dev / Comm.
4. **Card grid** — `auto-fill` grid with double-bezel cards (every card has 3D mouse tilt).
5. (Footer) — Every skill is rendered with name, category, description, GitHub link, install command, prompt, tags.

---

## Card Layout

<p align="center">
  <img src="viz/grid_layout.png" alt="Full 72-skill grid mockup"/>
</p>

Each card is a double-bezel container with:

1. **Name** — Geist 1.2rem bold, navy-clouded when pre-loaded.
2. **Category badge** — Bordered monospace chip (DESIGN / SYSTEM / UTILITY / DEV / COMM).
3. **Description** — 0.72rem muted shortform.
4. **GitHub link** — Either a hyperlink or `Built into Codebuff — no GitHub repo needed`.
5. **Install command block** — Dawn-blue copy-to-clipboard trigger: `npx skills add <repo>@<skill> --yes`
6. **Prompt block** — Italic copy-to-clipboard trigger for skill invocation.
7. **Tags** — Pastel monospace label chips.

---

## All 72 Skills

### PRE-LOADED (10) — built into Codebuff or already installed

| # | Skill | Category | Source |
|--:|---|---|---|
| 1 | banner-design | design | nextlevelbuilder/ui-ux-pro-max-skill |
| 2 | brand | design | nextlevelbuilder/ui-ux-pro-max-skill |
| 3 | design | design | nextlevelbuilder/ui-ux-pro-max-skill |
| 4 | design-system | system | nextlevelbuilder/ui-ux-pro-max-skill |
| 5 | draft | comm | Built-in (no GitHub) |
| 6 | find-session | utility | Built-in (no GitHub) |
| 7 | pin | utility | Built-in (no GitHub) |
| 8 | slides | design | nextlevelbuilder/ui-ux-pro-max-skill |
| 9 | ui-styling | design | nextlevelbuilder/ui-ux-pro-max-skill |
| 10 | ui-ux-pro-max | system | nextlevelbuilder/ui-ux-pro-max-skill |

### COMMUNITY DESIGN (9)

| # | Skill | Source |
|--:|---|---|
| 11 | frontend-design-ui-ux | ulpi-io/skills |
| 12 | frontend-ui-ux-design | dauquangthanh/hanoi-rainbow |
| 13 | ui-designer | olehsvyrydov/ai-development-team |
| 14 | design-tool-picker | majesticlabs-dev/majestic-marketplace |
| 15 | frontend | code-yeongyu/oh-my-opencode |
| 16 | ckm:design | nextlevelbuilder/ui-ux-pro-max-skill |
| 17 | llm-icon-finder | daymade/claude-code-skills |
| 18 | brand-logos | usenotra/skills |
| 19 | ascii-cli-logo-banner | partme-ai/full-stack-skills |

### COMMUNITY SYSTEM (1)

| # | Skill | Source |
|--:|---|---|
| 20 | setup-design-system | andrewvaughan/agent-council |

### COMMUNITY DEV (4)

| # | Skill | Source |
|--:|---|---|
| 21 | test-automator | sickn33/antigravity-awesome-skills |
| 22 | api-documenter | rmyndharis/antigravity-skills |
| 23 | test-auto | htlin222/dotfiles |
| 24 | developer-experience | 89jobrien/steve |

### COMMUNITY UTILITY (5)

| # | Skill | Source |
|--:|---|---|
| 25 | groove-utilities | andreadellacorte/groove |
| 26 | utilities | danielmiessler/personal_ai_infrastructure |
| 27 | productivity-ai-tools | omer-metin/skills-for-antigravity |
| 28 | utility-tools | vikiboss/60s-skills |
| 29 | git-repository | geoffjay/claude-plugins |

### TASTE-SKILL (13)

| # | Skill | Category |
|--:|---|---|
| 30 | brandkit | design |
| 31 | industrial-brutalist-ui | design |
| 32 | gpt-taste | design |
| 33 | image-to-code | dev |
| 34 | imagegen-frontend-mobile | design |
| 35 | imagegen-frontend-web | design |
| 36 | minimalist-ui | design |
| 37 | full-output-enforcement | dev |
| 38 | redesign-existing-projects | design |
| 39 | high-end-visual-design | design |
| 40 | stitch-design-taste | system |
| 41 | design-taste-frontend | design |
| 42 | design-taste-frontend-v1 | design |

Source: `Leonxlnx/taste-skill`

### COMPOSIOHQ (28)

| # | Skill | Category |
|--:|---|---|
| 43 | artifacts-builder | dev |
| 44 | brand-guidelines | design |
| 45 | canvas-design | design |
| 46 | changelog-generator | dev |
| 47 | competitive-ads-extractor | utility |
| 48 | connect | utility |
| 49 | connect-apps | utility |
| 50 | content-research-writer | utility |
| 51 | developer-growth-analysis | dev |
| 52 | domain-name-brainstormer | utility |
| 53 | file-organizer | utility |
| 54 | image-enhancer | design |
| 55 | internal-comms | comm |
| 56 | invoice-organizer | utility |
| 57 | langsmith-fetch | dev |
| 58 | lead-research-assistant | utility |
| 59 | mcp-builder | dev |
| 60 | meeting-insights-analyzer | utility |
| 61 | raffle-winner-picker | utility |
| 62 | skill-creator | dev |
| 63 | skill-share | utility |
| 64 | slack-gif-creator | utility |
| 65 | tailored-resume-generator | utility |
| 66 | template-skill | dev |
| 67 | theme-factory | design |
| 68 | twitter-algorithm-optimizer | utility |
| 69 | youtube-downloader | utility |
| 70 | webapp-testing | dev |

Source: `ComposioHQ/awesome-claude-skills`

### REMOTION + VIDEODB (2)

| # | Skill | Category | Source |
|--:|---|---|---|
| 71 | remotion-best-practices | dev | remotion-dev/skills |
| 72 | videodb | utility | video-db/skills |

---

## Tech Stack

- **HTML5** — single file, no dependencies.
- **Vanilla JavaScript** — no framework, no jQuery, no React.
- **IntersectionObserver API** — drives card fade-in on scroll.
- **CSS3** — perspective transforms for 3D mouse tilt, backdrop-filter for sticky glass pill, custom easing curves.
- **Geist** + **JetBrains Mono** — typography pair (loaded from Google Fonts).
- **Canvas API** — 50-particle proximity network with mouse interactivity.
- **Clipboard API** — `navigator.clipboard.writeText` for install command and prompt copy.

---

## Visual Generation Pipeline

This repo ships a Python viz/build.py that parses the JS `S=[]` array out of `skills_reference.html` and renders five visualization assets derived from the actual catalog data:

```
skills_reference.html  ->  viz/build.py  ->  viz/
                                            - hero_animation.gif
                                            - catalog_fadein.gif
                                            - categories.png
                                            - sources.png
                                            - grid_layout.png
                                            - ascii_diagram.png
```

To regenerate (requires `matplotlib` + `pillow`):

```bash
pip install matplotlib pillow
python viz/build.py
```

The parser is a tokenizer-based extractor (`_find_top_level_entries`) that handles `[]` inside prompt strings and resolves `G+"owner/repo"` JS string-concatenations to real GitHub URLs.

---

## Design System

| Token | Value | Use |
|---|---|---|
| `--bg-tactical` | `#0A0A0A` | Body background, hero, grid bg |
| `--bg-surface` | `#0F0F0F` | Card hover background |
| `--text-phosphor` | `#EAEAEA` | Primary text, card names |
| `--text-secondary` | `#999999` | Card descriptions |
| `--text-muted` | `#555555` | Labels, helper text |
| `--accent-dawn` | `#5B9BD5` | Hover accents, install commands, hero block |
| `--accent-glow` | `rgba(91,155,213,0.15)` | Glow shadows on hover |
| `--border-solid` | `#EAEAEA` | Card outer border |
| `--border-subtle` | `rgba(234,234,234,0.10)` | Inner dividers |
| `--pastel-tag` | `#1A1A1A` | Tag chip background |
| `--glass-blur` | `20px` | Sticky filter pill backdrop filter |
| `--cubic-editorial` | `cubic-bezier(0.32, 0.72, 0, 1)` | All animations |

---

## Key Interactions

| Interaction | Trigger | Result |
|---|---|---|
| Click install command | `navigator.clipboard.writeText(cmd)` | COPY label flashes dawn blue for 1.5s |
| Click prompt | `navigator.clipboard.writeText(pr)` | COPY label flashes dawn blue for 1.5s |
| Hover card | `mousemove` → `rotateX/Y(deg)` | 3D tilt, max 12deg |
| Scroll | `IntersectionObserver` (.06 threshold) | Card fade-in (translateY + blur) |
| Mouse move (hero) | parallax loop `requestAnimationFrame` | Hero, tag, accent block drift 4-18px |
| Mouse move (canvas) | proximity calc per particle | Particles within 100px of cursor draw connector lines |
| Filter chip click | `setF('all'\|'pre'\|'d'\|'s'\|'u'\|'v'\|'c', el)` | Re-renders grid with filter + updates count chip |
| Search input | `input.oninput` → `debounceRender(150ms)` | Filters S[] by name/desc/tag/url match |

---

## Run Locally

```bash
# Just open it
start skills_reference.html

# Or serve it
python -m http.server 8000
# then visit http://localhost:8000/skills_reference.html
```

---

## File Tree

```
72-skills-reference/
|-- README.md
|-- skills_reference.html         <- the catalog site (single file, all data inline)
|-- skillforge.html               <- expanded design system reference (related site)
|-- viz/
|   |-- build.py                  <- generator for all viz assets
|   |-- hero_animation.gif        <- hero reveal animation
|   |-- catalog_fadein.gif        <- staggered card fade-in
|   |-- categories.png            <- category distribution chart
|   |-- sources.png               <- top source repos chart
|   |-- grid_layout.png           <- full 72-skill grid mockup
|   |-- ascii_diagram.png         <- architecture diagram
```

---

## License

MIT — use freely.
