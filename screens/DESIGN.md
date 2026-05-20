---
name: Harbor Management System
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#434655'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0053db'
  primary: '#004ac6'
  on-primary: '#ffffff'
  primary-container: '#2563eb'
  on-primary-container: '#eeefff'
  inverse-primary: '#b4c5ff'
  secondary: '#505f76'
  on-secondary: '#ffffff'
  secondary-container: '#d0e1fb'
  on-secondary-container: '#54647a'
  tertiary: '#943700'
  on-tertiary: '#ffffff'
  tertiary-container: '#bc4800'
  on-tertiary-container: '#ffede6'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b4c5ff'
  on-primary-fixed: '#00174b'
  on-primary-fixed-variant: '#003ea8'
  secondary-fixed: '#d3e4fe'
  secondary-fixed-dim: '#b7c8e1'
  on-secondary-fixed: '#0b1c30'
  on-secondary-fixed-variant: '#38485d'
  tertiary-fixed: '#ffdbcd'
  tertiary-fixed-dim: '#ffb596'
  on-tertiary-fixed: '#360f00'
  on-tertiary-fixed-variant: '#7d2d00'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  headline-lg:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 24px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.02em
  label-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
  mono:
    fontFamily: jetbrainsMono
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  base: 4px
  container-padding: 24px
  gutter: 16px
  sidebar-width: 260px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 24px
---

## Brand & Style
The design system is engineered for high-utility server management, prioritizing clarity, reliability, and cognitive ease. The brand personality is that of a "quiet expert"—unobtrusive, highly functional, and dependable. It avoids decorative flair in favor of a **Corporate Modern** aesthetic that emphasizes information density and logical hierarchy.

The target audience consists of systems administrators and DevOps engineers who require a "heads-up display" of complex data. The UI evokes a sense of calm control through ample whitespace, a disciplined monochromatic foundation, and purposeful color application. Every visual element serves a functional purpose, ensuring that critical status changes are immediately identifiable without visual fatigue.

## Colors
The palette is rooted in a "Slate & Steel" philosophy. The primary background uses a very light slate to reduce screen glare during long work sessions, while borders use a slightly darker shade to define structure without creating heavy visual "cages."

- **Primary:** Deep Blue (#2563EB) is reserved strictly for primary actions and active navigation states.
- **Surface:** The main dashboard area uses #F8FAFC, while the sidebar and card containers use pure white (#FFFFFF) to create subtle layered depth.
- **Status:** These are high-saturation colors used sparingly in badges and small indicators to signify server health. They are the only "vibrant" elements in the interface.
- **Text:** Primary text uses a deep slate (#1E293B) for maximum contrast, while secondary metadata uses #64748B.

## Typography
The system utilizes **Inter** for all UI elements due to its exceptional legibility and neutral tone. To handle technical data such as IP addresses, logs, and terminal outputs, **JetBrains Mono** is employed to ensure character distinction (like 0 vs O).

Hierarchy is established through weight and color rather than drastic size changes. Most dashboard content lives within the 13px–14px range to maintain high information density. Uppercase labels are used for section headers and table headers to provide a distinct structural "anchor" for the eye.

## Layout & Spacing
This design system follows a **Fixed-Fluid Hybrid** model. The sidebar remains fixed at 260px, while the main content area fluidly expands. A 12-column grid is utilized for dashboard widgets, with 16px gutters to ensure density without overcrowding.

- **Grid:** Columns are typically grouped in spans of 3 (for small metrics), 4 (for status cards), or 6 (for charts/tables).
- **Density:** We utilize a "Compact" spacing philosophy. Vertical padding in tables and lists is kept to a minimum (8px–12px) to allow as many rows as possible to be visible above the fold.
- **Mobile:** On screens smaller than 768px, the sidebar collapses into a hamburger menu, and the 12-column grid reflows into a single-column vertical stack.

## Elevation & Depth
The system uses **Tonal Layering** and **Low-Contrast Outlines** instead of heavy shadows to maintain a professional, flat appearance.

- **Level 0 (Background):** #F8FAFC - The canvas.
- **Level 1 (Cards/Sidebar):** White (#FFFFFF) with a 1px solid border (#E2E8F0). No shadow. This is used for primary content containers.
- **Level 2 (Popovers/Modals):** White (#FFFFFF) with a 1px border and a subtle, soft shadow (0px 4px 12px rgba(0, 0, 0, 0.05)) to suggest temporary interaction.
- **Active State:** A subtle inner tint or a 2px left-border accent in the primary blue is used to indicate selection (e.g., active navigation items).

## Shapes
The shape language is **Soft (0.25rem)**. This provides a modern touch while maintaining the structured, architectural feel of a professional tool.

- **Buttons & Inputs:** 4px (0.25rem) corner radius.
- **Cards & Modals:** 8px (0.5rem) corner radius.
- **Badges:** 12px or fully rounded (pill) to distinguish them from interactive buttons.
- **Progress Bars:** Fully rounded to provide a distinct visual metaphor for "flow" and "completion."

## Components
- **Buttons:** Primary buttons use a solid #2563EB background with white text. Secondary buttons use a white background with a #E2E8F0 border and #475569 text.
- **Status Badges:** Small, pill-shaped indicators. Use a light tinted background (10% opacity of the status color) with high-contrast text for maximum readability (e.g., Success badge: #ECFDF5 background, #10B981 text).
- **Data Tables:** Headers use `label-md` with a subtle gray background (#F1F5F9). Rows have a 1px bottom border. Hover states use a very faint blue tint (#EFF6FF).
- **Input Fields:** 1px solid #E2E8F0 border. Focus state moves the border to #2563EB with a 2px outer "glow" at 10% opacity.
- **Sidebar Nav:** High-density list items. Active items use a light blue background (#EFF6FF) and a 2px solid #2563EB left-edge border.
- **Health Indicators:** Small 8x8px circles used within tables to show "Online" (Success) or "Offline" (Danger) status at a glance.
- **Metric Cards:** Simple white containers showing a large number (Headline-lg) and a small sparkline or percentage change indicator.
