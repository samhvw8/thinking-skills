# Multi-Level Visual Atlas Architecture (HTML + SVG/Canvas)

Build specification for the self-contained 5-view visual atlas output. Zero external CDN imports, zero network calls, zero dependency on external diagram engines.

## 1. Self-Contained HTML Contract

- Start with `<!doctype html>`, `<meta charset="utf-8">`, and `<meta name="viewport" content="width=device-width, initial-scale=1">`.
- Inline all CSS, SVG/Canvas rendering code, and embedded JSON data (`const ATLAS_DATA = {...};`) inside one `index.html` file so it opens offline via `file://` or an artifact viewer.
- Keep the **top-right corner** (`top: 0..56px, right: 0..220px`) clear of interactive buttons or sticky controls so host review toolbars never cover buttons. Place primary view tabs, search, `Download SVG`, `Copy Mermaid`, and theme toggle on the top-left / header bar.
- Support light editorial default (`#FAF8F4` warm paper background, `#1F2421` ink, crisp hairline borders, restrained domain accent palette) with optional dark toggle.
- Support keyboard shortcuts: `1–5` switch views, `/` focuses search, `Esc` closes the Inspector Drawer.

## 2. Five Required Views (Tabs + In-Place Drill-Down)

| View | Purpose | Interaction |
|---|---|---|
| **1. Macro Graph** | GoF-style labeled ontology graph showing 12–22 key nodes grouped by field/ring, directed verb-phrase edges, and 1–3 isolated boundary peers | Pan/zoom, hover/click highlights incident edges and opens Drawer, click **Zoom Cluster** drills in-place into View 2 |
| **2. Cluster Subgraphs** | Focused 5–10 node subgraphs per problem cluster or 2-field bridge, showing finer mechanisms, sub-types, and exact breaks | Breadcrumb bar (`Macro Graph > Cluster`) for in-place navigation plus sub-tab pills across clusters |
| **3. Lego / Brick Cuts** | 2-level fractal multi-lens decomposition (`brick-cut` style): Level-1 macro bricks + interactive Level-2 drill-down (`children`) across 2–3 lenses, plus a **Bank Addition Candidates Review Panel** | Concept selector + lens switcher (`cut: <lens>`), click bundled Level-1 bricks to drill into Level-2 atomic sub-bricks (`Macro > Lego > Concept > Brick`), filter candidates by confidence/action (`High`/`Medium`/`Low`/`New`/`Split`), inspect proof vs skepticism caveats, check approvals, and **Copy `/idea-mine` Queue** |
| **4. Taxonomy Tree / Mindmap** | Strict parent-child hierarchy (`root -> branches -> subtypes/opposites`) with field badges and problem tags | Expand/collapse branches (`+`/`-`), dynamic viewBox height so bottom nodes never clip, click node opens Drawer |
| **5. Bridges & 2-Field Combiner** | Filterable cross-field bridge cards plus an interactive **2-Field Combiner & Question Builder** | Pick `Sub-Brick` + `Operator` (`Borrow`, `Invert`, `Remove`, `Add Gate`, `Early Warning`) + `Target Field` -> emits spark question, `fails_when` warning, and one-click **Copy `/idea-forge` Prompt** |

## 3. Node Inspector Drawer & Bank Badges

Clicking any node in any view opens a side/bottom drawer (`top >= 68px` to stay below any top-right overlay) showing:
- Canonical term + field badge + ring tag + optional read-only 3-tier bank status (`In Bank (Exact: <slug>)`, `Sub-Brick Split (of <slug>)`, or `New / Unbanked`) across View 3 cards, View 5 bridge cards, and Drawer
- One-sentence plain definition + structural signature (`role`, `input`, `output`, `objective`, `constraint`)
- Diagnostic contrast ("How not to confuse with X")
- Incoming and outgoing ontology edges (`<Target> —[verb phrase]-> <Other>`)
- Cross-field twins + spark question + multi-lens sub-bricks (`Jump to Lego Cut`)
- Verified learning links strictly sorted `Tier 1` -> `Tier 2` -> `Tier 3 (Wikipedia last)`

## 4. Anti-Spaghetti SVG / Canvas Layout & Export Rules

### SVG First, Canvas Optional
- **Use inline `<svg>` by default** for Macro Graph, Cluster Subgraphs, Lego Cuts, and Taxonomy Tree: text stays crisp at any zoom, nodes/edges bind clean DOM listeners, and **Download SVG** serializes the active `<svg>` cleanly with embedded `<style>`.
- **Use `<canvas>` only** when explicitly building a massive >50-node exploration view, and still keep **Download SVG** working for active subgraphs and trees.

### Geometry, Readability & Export
- **Node caps:** 12–22 nodes in Macro Graph; 5–10 nodes per Cluster Subgraph; collapse deeper sub-branches by default in dense Taxonomy Trees.
- **Deterministic zoned/layered placement (no chaotic force hairballs):** assign explicit `(x, y)` coordinates or deterministic column/zone lanes with generous spacing so boxes never overlap.
- **Curved edges with label pills:** route directed edges with smooth quadratic Bezier arcs (`<path>` + `<marker>` arrowheads, per-edge `curve` offsets where paths cross) and render every edge label inside an opaque/soft-tinted pill `<rect>` matching the canvas background.
- **Keep labels tight:** node titles 1–3 words (+ tiny field subtitle pill); edge labels 2–4 words. Put full prose in the Drawer, never inside graph boxes.
- **Box sizing & edge corridors:** size node boxes wide enough for full titles (`>= 196px`), widen zone boxes past uppercase headers, and route edges through open corridors so no edge passes behind an unrelated node box.
- **Exports:** **Download SVG** injects `<defs><style>` into a cloned `<svg>` and downloads `<slug>-<view>.svg`; **Copy Mermaid** emits valid Mermaid `flowchart` (for graphs) or `mindmap` (for taxonomy tree) syntax to the clipboard.

## 5. Visual Verification Gate

Before presenting a generated `index.html`, verify it in a real browser or headless browser screenshot to confirm:
- Zero console errors and zero broken network dependencies.
- No clipped labels, overlapping node boxes, or unreadable edge pills across Macro, Subgraph, Lego Cuts, and Tree views.
- Clicking a node opens the Drawer with ordered links (`Wikipedia` strictly last), and **Download SVG** / **Copy Mermaid** work cleanly.
