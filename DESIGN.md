---
name: Bayora Infrastructure
colors:
  surface: '#10131a'
  surface-dim: '#10131a'
  surface-bright: '#363941'
  surface-container-lowest: '#0b0e15'
  surface-container-low: '#191b23'
  surface-container: '#1d1f27'
  surface-container-high: '#272a32'
  surface-container-highest: '#32353d'
  on-surface: '#e1e2ec'
  on-surface-variant: '#bbcabf'
  inverse-surface: '#e1e2ec'
  inverse-on-surface: '#2d3038'
  outline: '#86948a'
  outline-variant: '#3c4a42'
  surface-tint: '#4edea3'
  primary: '#4edea3'
  on-primary: '#003824'
  primary-container: '#10b981'
  on-primary-container: '#00422b'
  inverse-primary: '#006c49'
  secondary: '#ffb2b7'
  on-secondary: '#67001b'
  secondary-container: '#b50036'
  on-secondary-container: '#ffc2c4'
  tertiary: '#ffb95f'
  on-tertiary: '#472a00'
  tertiary-container: '#e29100'
  on-tertiary-container: '#523200'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#6ffbbe'
  primary-fixed-dim: '#4edea3'
  on-primary-fixed: '#002113'
  on-primary-fixed-variant: '#005236'
  secondary-fixed: '#ffdadb'
  secondary-fixed-dim: '#ffb2b7'
  on-secondary-fixed: '#40000d'
  on-secondary-fixed-variant: '#92002a'
  tertiary-fixed: '#ffddb8'
  tertiary-fixed-dim: '#ffb95f'
  on-tertiary-fixed: '#2a1700'
  on-tertiary-fixed-variant: '#653e00'
  background: '#10131a'
  on-background: '#e1e2ec'
  surface-variant: '#32353d'
typography:
  display-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 38px
    letterSpacing: -0.025em
  display-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 30px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 26px
    letterSpacing: -0.02em
  headline-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 22px
    letterSpacing: -0.015em
  body-default:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
    letterSpacing: -0.01em
  body-strong:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: -0.01em
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
    letterSpacing: 0em
  body-sm-strong:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0em
  code-default:
    fontFamily: JetBrains Mono
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
    letterSpacing: -0.01em
  telemetry-micro:
    fontFamily: JetBrains Mono
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
    letterSpacing: 0.02em
  badge-label:
    fontFamily: JetBrains Mono
    fontSize: 10px
    fontWeight: '600'
    lineHeight: 12px
    letterSpacing: 0.06em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  gutter: 1rem
  gutter-dense: 0.5rem
  margin: 1.5rem
  margin-mobile: 1rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 0.75rem
  space-lg: 1rem
  space-xl: 1.5rem
---

## Brand & Style

This design system targets high-assurance cryptographic AI safety, formal verification, and automated containment systems. The visual tone is clinical, uncompromising, and architecturally rigorous—drawing direct cues from Palantir Foundry, Cloudflare Radar, and Linear. 

The aesthetic is precision-engineered minimalism crossed with high-density data instrumentation. It communicates absolute computational determinism: operations do not "fail vaguely"; they yield verifiable traces, exact byte counts, and sub-millisecond execution fences. Visual noise is treated as a defect. The interface relies on crisp 1-pixel structural hairlines, dark inner-border luminosity, and clear data hierarchy to establish an operational environment where safety breaches and telemetry drifts can be diagnosed instantaneously.

## Colors

The system defaults to a dark operational baseline (`#0A0D14`), optimized for command rooms and mission-critical telemetry, while maintaining a synchronized light mode (`#F8FAFC`). Surfaces are treated as physical containment layers:

### Primary & Semantic Accents
- **Signal Emerald (`#10B981` dark, `#059669` light):** Verified states, cryptographic signature attestations, active model fences, and zero-drift operational parity.
- **Anomaly Crimson (`#F43F5E` dark, `#E11D48` light):** Model alignment breach, memory leak, unverified execution attempt, canary trip, or containment termination.
- **Timing Hold Amber (`#F59E0B` dark, `#D97706` light):** Cryptographic verification latency, rate-limiting queue, quarantine state, or key rotation grace period.

### Surfaces & Boundaries
- **Canvas Baseline:** Obsidian Void (`#0A0D14`) for dark mode; Crisp Alabaster (`#F8FAFC`) for light mode.
- **Surface Level 1 (Elevated):** Bunker Slate (`#111622`) dark; Pure Paper (`#FFFFFF`) light. Used for primary tool panels, audit logs, and viewport containers.
- **Surface Level 2 (Subtle/Nested):** Tactical Trench (`#161D2B`) dark; Cool Slate (`#F1F5F9`) light. Used for code block enclosures, table headers, and inactive telemetry wells.
- **Structural Boundaries:** 1px Hairlines using `#1E2637` (dark) and `#E2E8F0` (light). Never use thick dividers or soft, unfocused drop shadows to denote structural separation.

## Typography

Typography enforces a strict operational separation between conceptual human semantics and computational runtime reality:

1. **Display & Section Anchors (Plus Jakarta Sans):** Applied strictly to system-level designations, view titles, and top-level module headers. Weights are restrained to 600 with negative tracking for compact authority.
2. **Interface & Operational Prose (Inter):** Handles configuration labels, documentation streams, explanatory metadata, and standard user interactions. Tuned for density, legibility, and high-speed situational scanning.
3. **Execution, Verification & Telemetry (JetBrains Mono):** Reserved strictly for SHA-256 signatures, memory pointers, latencies, UTC timestamps, JSON payloads, syscall logs, and micro-badge states. Uppercase transformation is enforced on all hex digests, operational flags, and system state labels (`badge-label`).

## Layout & Spacing

The layout is constructed around an analytical 12-column fluid grid engineered for multi-pane control surfaces, split trace inspectors, and nested data streams.

- **Desktop (1440px+):** Fixed side-rail navigation (compact 64px or expanded 240px) with multi-pane work surfaces spanning 12 columns. Standard column gutter is `gutter` (16px), reducing to `gutter-dense` (8px) within code review consoles and real-time inspector panels. Margins are fixed at `1.5rem`.
- **Tablet (768px - 1439px):** Inspector panels collapse into slide-out drawers or sequential vertical stacks. Grid steps down to an 8-column layout with 16px gutters and margins.
- **Mobile (< 768px):** Single-column stack with persistent bottom command anchor. Outer margins reduce to `margin-mobile` (1rem). Telemetry tables horizontally scroll within dedicated containment boundaries while freezing identifier columns.
- **Spacing Rhythm:** Internal component spacing follows a dense 4px base scale: 4px (`space-xs`), 8px (`space-sm`), 12px (`space-md`), 16px (`space-lg`), and 24px (`space-xl`). Excessive padding that forces low-density scrolling is strictly avoided.

## Elevation & Depth

Visual depth avoids soft atmospheric drop shadows. Spatial hierarchy is defined via strict tonal layering, interior bevel borders, and micro-glow luminescence:

- **Flat Spatial Layering:** 
  - Canvas: `#0A0D14`
  - Structural Panels: `#111622` with a 1px border of `#1E2637`
  - Active Data Insets: `#161D2B` with a 1px border of `#1E2637`
- **Inner-Border Glow (Dark Mode Depth):** High-priority panels, focused input terminals, and modal containers achieve separation via an interior inset hairline:
  `box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.05), 0 0 0 1px #1E2637`.
- **Active State Radiance:** Verified items or actively monitored models introduce a focused 1px exterior ring with a minimal, tight blur:
  `0 0 12px rgba(16, 185, 129, 0.15)`.
- **Light Mode Elevation:** Uses layered structural contrast. Surface `#FFFFFF` sits above `#F8FAFC` via a 1px border of `#E2E8F0` accompanied by a micro-shadow: `0 1px 2px 0 rgba(0, 0, 0, 0.04)`.

## Shapes

The shape system is industrial, disciplined, and compact:

- **4px Radius (`rounded`):** Applied to micro-badges, code chips, tags, input fields, and standard buttons. Establishes a precision-machined edge.
- **6px Radius (`rounded-lg`):** Applied to telemetry cards, floating toolbars, modal windows, and data tables.
- **10px Radius (`rounded-xl`):** Strictly reserved for top-level operational dashboard shells and viewport containment blocks.
- **0px Radius:** Preserved for split-pane dividers, docked terminal streams, and tabular inspection grids to maintain seamless 1px boundary joins without edge artifacting.

## Components

### Buttons & Interactive Triggers
- **Primary Action (Verified/Deploy):** Background of Signal Emerald (`#10B981`), text color `#0A0D14` (Inter 600, 13px), 4px border radius. Hover introduces subtle brightness (`#34D399`) and a 1px emerald halo. Active state scales to `0.99`.
- **Secondary Action (Neutral Command):** Background `#111622`, 1px border `#1E2637`, text `#F8FAFC`. Inset top highlight `inset 0 1px 0 rgba(255, 255, 255, 0.04)`. Hover transitions border to `#374151`.
- **Destructive/Containment Action:** Translucent Anomaly Crimson background `rgba(244, 63, 94, 0.12)`, 1px border `rgba(244, 63, 94, 0.35)`, text `#F43F5E`. Hover fills to solid `#F43F5E` with `#FFFFFF` text.

### Clinical Micro-Badges
- Height: 20px. Monospaced font (`badge-label`), uppercase, letter-spacing `0.06em`.
- Padding: 2px 6px. Radius: 4px.
- **Verified State:** Background `rgba(16, 185, 129, 0.10)`, text `#10B981`, border `1px solid rgba(16, 185, 129, 0.25)`. Prepended with an emerald 4px pulsed or solid status dot.
- **Breach State:** Background `rgba(244, 63, 94, 0.10)`, text `#F43F5E`, border `1px solid rgba(244, 63, 94, 0.30)`.
- **Hold State:** Background `rgba(245, 158, 11, 0.10)`, text `#F59E0B`, border `1px solid rgba(245, 158, 11, 0.25)`.

### Form Inputs & Terminal Controls
- Background: `#0A0D14`. Border: 1px solid `#1E2637`. Radius: 4px.
- Height: 32px for dense operational panels; 36px for primary forms.
- Text: `#F8FAFC` (Inter 13px). Placeholder: `#475569`.
- Focus State: Border transitions to `#10B981`, inner glow `inset 0 0 0 1px #10B981`, eliminating standard browser focus outlines.

### Data Cards & Telemetry Containers
- Background: `#111622`. Border: 1px solid `#1E2637`. Radius: 6px.
- Card Header: Separated by a 1px border bottom (`#1E2637`), 8px vertical padding, 12px horizontal padding. Features title in Plus Jakarta Sans (13px, weight 600) and trailing metadata in JetBrains Mono (`telemetry-micro`).

### Specialized Cryptographic Components
- **Trace Inspector & Hash Stream:** Alternating rows using `#111622` and `#161D2B`. SHA-256 hashes split visually: first 6 characters bolded white, middle truncated or muted (`#475569`), final 6 characters highlighted in Signal Emerald or Anomaly Crimson depending on verification status.
- **Containment Grid Divider:** Dynamic 1px lines that shift from `#1E2637` to `#F43F5E` when a monitored agent breaches security bounds.