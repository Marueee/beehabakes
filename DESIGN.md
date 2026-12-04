---
name: BeehaBakes
description: Home-baked brownie bites from Kapar, presented as one kek batik slab cut open, layer by layer.
colors:
  purple: "#310f8f"
  purple-dark: "#240a68"
  purple-light: "#6a3ee0"
  honey: "#f5c518"
  honey-light: "#fae27a"
  ground: "#1b0d33"
  cocoa: "#2b1b35"
  text-dim: "#5a4a75"
  lavender: "#f5f0ff"
  lavender-deep: "#e9e0ff"
  white: "#ffffff"
  on-dark: "#f3eeff"
  on-dark-dim: "#c9bce8"
  line: "rgba(49, 15, 143, 0.14)"
typography:
  display:
    fontFamily: "Playfair Display, Georgia, serif"
    fontSize: "clamp(3rem, 6.4vw, 6rem)"
    fontWeight: 700
    lineHeight: 0.98
    letterSpacing: "-0.03em"
  numeral:
    fontFamily: "Playfair Display, Georgia, serif"
    fontSize: "clamp(6rem, 12vw, 11rem)"
    fontWeight: 800
    lineHeight: 0.8
    letterSpacing: "-0.04em"
    fontFeature: "lnum"
  headline:
    fontFamily: "Playfair Display, Georgia, serif"
    fontSize: "clamp(2.4rem, 5vw, 4.5rem)"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Playfair Display, Georgia, serif"
    fontSize: "clamp(2rem, 3.4vw, 3.1rem)"
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: "-0.02em"
  accent:
    fontFamily: "Playfair Display, Georgia, serif"
    fontSize: "19px"
    fontWeight: 500
    lineHeight: 1.35
  price:
    fontFamily: "Playfair Display, Georgia, serif"
    fontSize: "30px"
    fontWeight: 700
    lineHeight: 1.05
    fontFeature: "lnum, tnum"
  lede:
    fontFamily: "DM Sans, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "DM Sans, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.6
  button:
    fontFamily: "DM Sans, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 700
    lineHeight: 1
  label:
    fontFamily: "DM Sans, system-ui, sans-serif"
    fontSize: "13px"
    fontWeight: 700
    lineHeight: 1.6
    letterSpacing: "0.08em"
rounded:
  sm: "12px"
  md: "14px"
  lg: "22px"
  pill: "999px"
spacing:
  gutter: "clamp(20px, 4vw, 56px)"
  container: "1320px"
  layer: "clamp(88px, 12vw, 160px)"
  layer-head: "clamp(40px, 5vw, 64px)"
  seam: "14px"
  panel: "clamp(28px, 4vw, 60px)"
components:
  button-honey:
    backgroundColor: "{colors.honey}"
    textColor: "{colors.ground}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "15px 26px"
  button-honey-hover:
    backgroundColor: "{colors.honey-light}"
    textColor: "{colors.ground}"
  button-purple:
    backgroundColor: "{colors.purple}"
    textColor: "{colors.white}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "15px 26px"
  button-purple-hover:
    backgroundColor: "{colors.purple-dark}"
    textColor: "{colors.white}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "15px 26px"
  button-ghost-hover:
    textColor: "{colors.honey}"
  pill:
    backgroundColor: "{colors.lavender}"
    textColor: "{colors.purple}"
    rounded: "{rounded.pill}"
    padding: "6px 12px"
  badge:
    backgroundColor: "{colors.honey}"
    textColor: "{colors.ground}"
    rounded: "{rounded.pill}"
    padding: "8px 14px"
  product-block:
    backgroundColor: "{colors.white}"
    textColor: "{colors.cocoa}"
    rounded: "{rounded.md}"
    padding: "{spacing.panel}"
  panel-light:
    backgroundColor: "{colors.lavender}"
    textColor: "{colors.cocoa}"
    rounded: "{rounded.lg}"
    padding: "clamp(24px, 3.4vw, 48px)"
  panel-dark:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.lg}"
    padding: "clamp(32px, 5vw, 72px)"
  icon-tile:
    backgroundColor: "{colors.purple}"
    textColor: "{colors.honey}"
    rounded: "18px"
    size: "64px"
  nav:
    backgroundColor: "{colors.ground}"
    textColor: "{colors.on-dark-dim}"
    height: "72px"
---

# Design System: BeehaBakes

## Overview

**Creative North Star: "The Cut Slab"**

The whole site behaves like a kek batik slab sliced open. Dark strata of cocoa-plum and brand purple are the chocolate; white and lavender sections are the cut faces you read on; honey is the knife. Every section is a layer, separated from the next by a thin honey line that draws itself across the page as you scroll, and the hero, a light lavender cut face, carries a real-time 3D slab of biscuit mosaic in chocolate that splits along that same line.

The feel is warm, confident and small-batch: big Playfair headlines with tight tracking, generous layer padding, real product photography doing the selling, and one loud colour (honey) reserved for the edge and the action. Density is low; each layer carries one idea and one emblematic object (a slab, a product block, a stack of event cards, a giant numeral). Nothing is dressed as luxury chocolatier gloss or factory polish; corners are soft, shadows are plum-tinted, and the stamp, dotted price leaders and tilted review shards keep it handmade.

**Key Characteristics:**
- Alternating dark strata (ground, purple, purple-dark) and light cut faces (white, lavender), joined by a 3px honey knife-line.
- Honey is the active edge: primary buttons, knife-lines, focus rings, text selection, badges.
- Playfair Display for voice (headlines, prices, numerals, italic captions); DM Sans for work (body, buttons, labels).
- Pill-shaped actions and chips; softly rounded slabs (14px) and panels (22px).
- Long, negative-spread, plum-tinted shadows only on things that lift off a layer.
- Motion is a slow, smooth slice: Lenis scroll, expo-out reveals, words pouring up out of masked lines.

## Colors

A two-voice palette: deep plum-purple strata and honey yellow, set on white and pale lavender reading faces.

### Primary
- **Brand Purple** (#310f8f): the menu stratum's ground, product titles and prices, headline ink on every light face, purple order buttons inside product blocks, icon tiles. The colour the brand is recognised by.
- **Deep Strata Purple** (#240a68): the events stratum and the purple button's hover. One step darker so stacked layers read as distinct strata.
- **Violet Glow** (#6a3ee0): light only. Soft radial glows behind the hero slab, italic event-type captions, scrollbar thumb, social-icon hover. Never a surface fill.

### Secondary
- **Honey** (#f5c518): the knife. Primary order buttons, the knife-line between layers, focus outlines, `::selection`, best-seller badges, the dashed pre-order stamp, progress bars under order numerals. On dark grounds it may carry text; on white it is only ever a fill or a line.
- **Pale Honey** (#fae27a): honey button hover and small honey-toned text on purple grounds where full honey would vibrate.

### Neutral
- **Night Ground** (#1b0d33): the deepest stratum: food-safety panel, footer, nav when solid, lightbox backdrop, and the text colour on honey fills.
- **Cocoa Ink** (#2b1b35): default body text on light faces; also the chocolate squares in the brand mark.
- **Dusk Ink** (#5a4a75): secondary text on light faces: ledes, product descriptions, step copy, contact labels.
- **Lavender Face** (#f5f0ff): reading sections (Why, Contact), the first event card, chip backgrounds.
- **Deep Lavender** (#e9e0ff): image wells while photos load, the third event card, map well.
- **White Face** (#ffffff): body background, product blocks, review and order sections, contact details card.
- **Moonlit Lavender** (#f3eeff): primary text on dark strata.
- **Dim Lavender** (#c9bce8): secondary text on dark strata: footer, safety panel, events intro.
- **Purple Hairline** (rgba(49, 15, 143, 0.14)): 1.5px rules for price rows, why-list rows and contact rows.

### Named Rules
**The Knife Rule.** Honey marks the edge and the action, nothing else. If an element is not a primary action, a layer boundary, a focus state or a pre-order signal, it is not honey.

**The Honey Never Writes On White Rule.** Honey (#f5c518) on white is roughly 1.6:1. On light faces honey is only a fill (with Night Ground text on it) or a line; honey text lives only on ground, purple or purple-dark.

**The Purple Ink Rule.** Headlines on light faces are Brand Purple; body is Cocoa Ink; secondary copy is Dusk Ink. No pure black anywhere.

## Typography

**Display Font:** Playfair Display (with Georgia, serif)
**Body Font:** DM Sans (with system-ui, sans-serif)

**Character:** A high-contrast bookish serif doing the talking, tightly tracked and heavy, against a friendly geometric sans that stays out of the way. The serif is the baker's handwriting on the box; the sans is the order slip.

### Hierarchy
- **Display** (700, clamp(3rem, 6.4vw, 6rem), 0.98, -0.03em): the hero headline only; its second line drops to honey.
- **Numeral** (800, clamp(6rem, 12vw, 11rem), 0.8, -0.04em, lining figures): the four order-step numbers, each underlined by a honey bar that fills on scroll.
- **Headline** (700, clamp(2.4rem, 5vw, 4.5rem), 1.05, -0.02em): one per layer, max ~14ch, balanced wrapping.
- **Title** (700, clamp(2rem, 3.4vw, 3.1rem)): product names, safety and event card titles. Smaller titles (why-list, steps) scale down to ~1.4–2.1rem on the same face.
- **Accent** (Playfair italic, 18–20px): product categories, event types, review captions. The only italic in the system.
- **Price** (700, 30px, lining tabular numerals): prices at the end of dotted leaders.
- **Lede** (DM Sans 400, 18–19px, 1.6): section intros, max 38–46ch.
- **Body** (DM Sans 400, 17px, 1.6; 16px under 520px): running copy, max ~46ch in product blocks.
- **Button** (DM Sans 700, 16px, line-height 1): all actions.
- **Label** (DM Sans 700, 13px, 0.08em, uppercase): contact detail field labels and the stamp's small caps. Data labels only.

### Named Rules
**The Serif Speaks, Sans Works Rule.** Anything that should be remembered (headlines, prices, numerals, captions) is Playfair; anything that is read or tapped (body, buttons, labels, nav) is DM Sans. A mobile menu is the one place nav links go serif, at 26px.

**The Plain Price Rule.** Prices are always Playfair 700 in Brand Purple with tabular lining numerals, preceded by a dotted leader from the item name. Never hidden, never smaller than the item name.

## Layout

A single centred column, `min(100% - 2 × gutter, 1320px)`, with a fluid gutter of 20–56px. Every section is a full-bleed layer with clamp(88px, 12vw, 160px) vertical padding; a layer head (headline left, lede right, wrapping) sits 40–64px above its content. Inside layers, content groups are separated by a tight 14px seam (product blocks, contact grid, safety items) so the stratum colour shows through between pieces like the gaps between cut blocks.

Grids are asymmetric two-column splits (roughly 1.05 : 1 to 1 : 1.5); product blocks alternate image left and right. Reviews are four tilted shards in a staggered row; events are sticky cards that stack as you scroll (offsets 96 / 120 / 144px from the top); order steps are four columns of giant numerals.

Responsive: at 1080px the safety panel and event cards collapse to one column. At 900px the nav becomes a toggle with a full-width white dropdown, the hero stacks with the slab above the copy (slab 52svh, copy anchored to the bottom), and the page tightens to keep scrolling short: sections pad 64px, the three products become one swipe row with sticky Box / Balang / Kek Batik jump tabs, reviews and each event's photos become swipe rows (scroll-snap, the next item peeking in), steps stay 2×2 at smaller numerals, the map drops to 240px, sticky event stacking is turned off, and a full-width honey order button floats at the bottom of the screen once the hero's own Order Now has scrolled off. At 520px body drops to 16px.

## Elevation & Depth

Depth is mostly tonal: strata of different darkness and the honey knife-line do the layering. Shadows exist but are reserved for objects that sit on top of a layer (buttons, badges, photos, stacked event cards), and they are long, soft, negative-spread and tinted toward plum or night ground rather than neutral grey.

### Shadow Vocabulary
- **Honey lift** (`box-shadow: 0 10px 24px -12px rgba(12, 4, 28, 0.55)`; hover `0 16px 30px -14px rgba(12, 4, 28, 0.6)`): honey buttons.
- **Purple lift** (`box-shadow: 0 10px 28px -12px rgba(49, 15, 143, 0.6)`): purple buttons.
- **Badge** (`box-shadow: 0 8px 20px -8px rgba(0, 0, 0, 0.4)`): honey badges on photos.
- **Shard** (`box-shadow: 0 30px 60px -30px rgba(49, 15, 143, 0.45)`): tilted review screenshots.
- **Stack edge** (`box-shadow: 0 -24px 60px -30px rgba(0, 0, 0, 0.55)`): sticky event cards; the shadow casts upward onto the card beneath.
- **Hero object** (`box-shadow: 0 40px 80px -30px rgba(0, 0, 0, 0.7)` / `0 50px 90px -40px rgba(0, 0, 0, 0.8)`): the hero slab fallback image.
- **Nav solid** (`box-shadow: 0 8px 30px -18px rgba(0, 0, 0, 0.6)` with `backdrop-filter: saturate(1.4) blur(14px)` over 86% ground): the nav once scrolled.

### Named Rules
**The Strata First Rule.** Separate sections by changing the stratum and drawing the knife-line, not by adding shadow. A shadow means "this object sits on the layer", never "this is a new section".

## Shapes

Soft but not bubbly. Actions, chips, badges and the nav hover state are full pills (999px). Product blocks and small inner tiles use a 14px corner; large panels (event cards, safety panel, map, contact card) use 22px; image thumbnails and utility squares (gallery, social, close button) use 12px; icon tiles 14–18px. Lines are the other shape language: 1.5px purple hairlines for list rows, 2px dotted leaders for prices, 2px dashed honey for the pre-order stamp and note, 3px honey for the knife-line and 4px honey bars for step numerals and the top edge of the safety panel. Small deliberate tilts (the -8° brand mark, -12° stamp, -2° note, ±3–6° review shards, 4° hero fallback) are the handmade counterweight to the clean grid.

## Components

### Buttons
Honey slabs: chunky pills that lift on hover.
- **Shape:** full pill (999px), 15px × 26px padding, 10px gap for a leading icon (18px).
- **Honey (primary):** honey fill, Night Ground text. The WhatsApp order action everywhere: nav, hero, menu, events, floating mobile bar. Hover goes to Pale Honey and rises 2px; active presses back to 0 and scales to 0.98.
- **Purple:** Brand Purple fill, white text. Used for per-product order buttons inside white product blocks, where honey would disappear on white. Hover darkens to Deep Strata Purple and rises 2px.
- **Ghost:** transparent with a 1.5px moonlit border at 35%, on dark grounds only. Hover turns border and text honey.
- **Focus:** every focusable element gets a 3px honey outline at 3px offset.
- **Transition:** transform and shadow at 0.4s on the house ease-out (cubic-bezier(0.16, 1, 0.3, 1)); colours at 0.3s.

### Chips
- **Pill:** Lavender Face background, Brand Purple text, DM Sans 600 13px, 6px × 12px. Product attributes only; not interactive.
- **Badge:** honey fill, Night Ground text, 700 13px, pinned top-left on product photos with the badge shadow. Optional leading star icon.

### Cards / Containers
- **Product block (cut block):** white, 14px corners, two-column split with a parallax photo on one side (deep lavender well) and body padded clamp(28px, 4vw, 60px) on the other; min-height 520px on desktop. Contents in order: title, italic category, description, pills, price rows, purple order button. When a treat has more than one photo, desktop scroll pins the block and wipes to the next photo behind a honey knife-edge with step bars. On phones there is no scroll swap; a white pill chip on the photo ("3 photos", or "View photo") and a tap anywhere on the photo open the gallery lightbox.
- **Logo:** the real BeehaBakes mark (images/hero.png, white script with a purple outline), cropped to its artwork through an inline SVG viewBox. 52px tall in the nav; in the footer it sits on a white 16px-cornered label so the purple outline reads on Night Ground. Never redrawn or re-lettered.
- **Gallery lightbox:** native dialog on a blurred Night Ground backdrop; honey close button, round white prev/next buttons, a honey "2 / 3" counter beside the caption; arrow keys and a horizontal swipe step through the set (a product's photos, an event's photos, or the reviews).
- **Event card:** 22px corners, lavender / white / deep-lavender in sequence, sticky-stacked with the upward stack-edge shadow, text column plus a photo gallery of 12px-cornered thumbnails that zoom on hover.
- **Dark panel:** Night Ground, 22px corners, a 4px honey bar across the top edge, inner items on 5% white tiles at 14px.
- **Icon tile:** Brand Purple square with a honey icon (64px, 18px corners in lists; 48px, 14px corners with a white icon in contact details).

### Price Row
A signature element. Item name (DM Sans 500) — a 2px dotted leader at 25% purple that stretches to fill — price (Price style). Rows are separated by 1.5px purple hairlines, top and bottom.

### Navigation
- Fixed, 72px tall, transparent over the light hero with Ink wordmark and Muted links; becomes 86% white with blur and a soft purple shadow after scrolling, and hides upward on scroll-down.
- Brand: a honey rotated square with a 3×3 cocoa grid (the biscuit mosaic), then "Beeha" in white and "Bakes" in honey, Playfair 700 24px.
- Links: DM Sans 500 15px in Dim Lavender, pill hover with 8% white fill and white text; a compact honey order button closes the row.
- Mobile (≤900px): 46px toggle; dropdown on Night Ground with Playfair 26px links and a full-width honey button.

### The Slab (hero signature)
A three.js kek batik slab fills the right ~60% of the hero and splits along a honey knife as the visitor scrolls. Each of its 6×6 squares is cut from procedural textures modelled on the real slab: the four cut faces show jagged broken-biscuit shards packed in chocolate (colour, bump and roughness maps, a unique window per face), and the glazed top lets blurred Marie-biscuit imprints show through, running across the cuts. It sits on a glossy Brand Purple board with crumbs, lit warm with a honey point light. A tilted photo of the real kek batik stands in until WebGL is live, and stays as the no-WebGL / no-JS view. Under reduced motion the slab renders whole and still. The hero copy carries a plain price line under the actions: "Brownie Bites from RM18 · Pre-order 2–3 days".

### Pre-order Stamp
A 128px circle (96px on mobile) with a 2px dashed honey border, rotated -12°, carrying a small-caps label and "2–3 Days" in Playfair. The same dashed honey language repeats in the menu's pre-order note pill.

## Do's and Don'ts

### Do:
- **Do** alternate dark strata (#1b0d33, #310f8f, #240a68) with light faces (#ffffff, #f5f0ff) and seam them with the 3px honey knife-line.
- **Do** make every order action a honey pill on dark grounds and a purple pill inside white product blocks, each opening WhatsApp.
- **Do** set headlines, prices, numerals and captions in Playfair Display, and everything read or tapped in DM Sans.
- **Do** show prices as Playfair 700 Brand Purple with tabular lining numerals at the end of a dotted leader.
- **Do** use real product and event photography inside rounded wells, with deep lavender (#e9e0ff) as the loading colour.
- **Do** tint shadows toward plum or night ground and keep them long and negative-spread.
- **Do** honour reduced motion: the slab renders whole and still, Lenis is off, and transitions collapse to near-zero.

### Don't:
- **Don't** set honey text or thin honey icons on white or lavender; honey on light faces is a fill or a line only.
- **Don't** use pure black or neutral grey for text, grounds or shadows; the darks are plum (#1b0d33, #2b1b35).
- **Don't** separate sections with shadows or boxed cards; change the stratum and draw the knife-line.
- **Don't** introduce a third accent hue; Violet Glow (#6a3ee0) is light, not a surface colour.
- **Don't** put small uppercase tag labels above section headlines; the headline opens the layer.
- **Don't** square off actions or chips; actions are full pills.
