# Phase 33 — Directory design pilot

Scope: homepage and the nine regional hubs. The rest of the site is unchanged. Base: merged Phase 32, `f27bb853244c677a82f2cf5689a472913dad567c`.

## Design
- First-view title, city/number search, search live status, existing illustrated hero and compact story/coverage figures grouped into a responsive, two-column arrival panel on wide viewports.
- The nine regional guides are promoted to larger, clear cards; the separate original region jump links remain as compact, keyboard-visible controls.
- Deep green, warm white and the existing editorial palette; no new fonts, scripts, icon library, remote assets or other dependencies.
- Full source disclosure, operator reference counts and companion links preserved. Regional hubs retain existing hero, introductory copy, checklist, all 220 combined city links, and 20 operator-reference labels.
- City links and search field have generous minimum target sizes, mobile-first wrapping, accessible focus and skip links; reduced-motion handling.
- Existing search/filter code is unchanged. Home and regional-page new navigation targets are local fragments.

## Quality checks
- All 230 original sitemap URLs are preserved; independent parsing checked one H1 and canonical/title/description uniqueness on all 230 pages, max depth 1, no orphan page.
- 2,486 internal link references; 249 resolved fragments; 700 local image/stylesheet resources; no missing local targets. All original href occurrences and IDs on the ten edited pages are preserved.
- All 220 city HTML pages match the base byte for byte; all existing images, metadata and schema values apart from the ten actual modification timestamps are preserved.
- New styles apply only to these ten pages. Checked foreground/background contrast ratios of 7.11:1 to 12.51:1.
- Mocked DOM / actual existing JavaScript tests pass initial Tokyo query, numeric 003, accent-aware São Paulo, no match and clear (220 cards).
- Actual interactive visual browser testing was not performed by this local build: the installed Chromium wrapper's underlying binary is unavailable. Visual review is required before claiming rendered layouts or WCAG conformance.

Does not claim search indexing, rankings, verified in-person visits, or improved measured performance.
