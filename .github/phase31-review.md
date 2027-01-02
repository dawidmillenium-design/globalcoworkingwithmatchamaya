# Phase 31 — canonical navigation, social previews and useful 404

Review-only proposal; no publication until explicit approval of the exact PR.

- Every one of the 220 city stories has two canonical directory links instead of `index.html` and `index.html#region-N`: 440 links corrected. All region fragments, all other links and all city narrative paragraphs preserved.
- All 220 directory cards now have descriptive city coworking story labels. Numeric badges remain visible and searchable but are marked `aria-hidden`; spacing no longer glues a number to the city. Search supports a query parameter from the recovery page, with a visible match count. It remains accent-insensitive.
- 221 PNG social previews, each 1200×630, derived from existing 1200×600 SVG with 15-pixel edge-padding at top/bottom; no cropping or stretching. All 221 original SVG assets and visible hero references remain byte-identical. Open Graph and X/Twitter now reference PNG, large-card metadata, accessible alt text and matching dimensions. JSON-LD ImageObject aligned to PNG representation. Social platform previews not guaranteed; no platform-specific posting performed.
- `404.html` includes directory return, 9 region anchors, search form and fiction disclosure; noindex, not in sitemap. Hosting behavior for arbitrary nonexistent URLs will be verified after deployment.
- All 221 original canonical sitemap locs preserved; lastmod/dateModified reflect this actual batch edit, no invented datePublished. Archived off-sitemap content remains untouched. Host robots and Search Console verification are separate, not part of this proposal.
- Reproducible renderer and SHA256 image ledger included. 221 images total 5,154,932 bytes; all under 26 KB, 221 distinct hashes; original SVG hashes checked.
- QA: 221/221 existing H1/canonical/title/description, all article paragraphs except updated byline timestamp, all original hrefs except 440 intentional canonical substitutions; no duplicate ids; all 221 OG/X/JSON-LD PNG mappings checked. 404 not in sitemap; 220 cards and 9 regions preserved. Static and mocked search tests, not a formal browser accessibility audit.
- No paid image or SEO credits used. No ranking/indexing/traffic claims.

## Concurrent regional architecture expansion

- Nine new `/regions/<slug>.html` landing pages with exact city counts, distinct planning/checklist content, accurate fictional editorial disclosure, visible breadcrumbs and matching BreadcrumbList and ItemList structured data. All 220 existing cities link to their corresponding regional hub; home links directly to each new hub while retaining the 220 direct searchable city cards, so click depth remains one. No existing city URL renamed or noindexed. 230 sitemap URLs (221 original + 9 regional). Four hundred forty original legacy directory link substitutions plus 220 region breadcrumbs; 404 updated with regional navigation.
- Regional pages use the explicitly generic global-directory PNG and SVG, not invented regional imagery (230 page mappings, 221 unique image files). The final batch timestamp reflects actual changes on all pages. Additional QA: 230 unique titles, descriptions, canonicals, 2,485 internal links, 238 fragments, 230 local hero references, zero orphan URLs, no link errors. Original article content preserved.
