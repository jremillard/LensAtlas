# Laser scanning lens of plastic, 2 elements, for a 9 inch line

- lens: US5196957A/embodiment
- source: US5196957A
- example: Tables A and B, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 26.6
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for a laser printer, by Olive Tree Technology, made of two thin plastic lenses of
even thickness, so that they can be molded without sink marks. Toroidal surfaces image the mirror
facet onto the drum across the scan line, so that a tilted facet does no harm. The spot does not run
at an even speed; the electronics corrects that. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm. It is not in the patent.
- Toroid: y is along the scan line, x across it. The arc across the scan line is turned about a line
  parallel to x with the radius y.

## System

- Object at infinity.
- Stop: 20.32 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 26.6 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -60.44438 | 6.35 | 1.5716 | element 1, polycarbonate |
| 2 | toroid | y: -47.20082, x: -63.07836 | 58.42 | air |  |
| 3 | toroid | y: -108.4072, x: -53.09108 | 6.35 | 1.5716 | element 2, polycarbonate |
| 4 | toroid | y: -86.52256, x: -22.24024 | 200.4314 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image along the scan line, from the last surface |  | 200.4314 | mm | 0.802 | printed | data of Tables A and B, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent gives the table in inches. Here every length is multiplied by 25.4.
- The index of the plastic (polycarbonate, Lexan) and the wavelength are not printed. The patent
  only speaks of an infrared laser diode. 1.5716 at 780 nm is the usual value for polycarbonate.
  With it the paraxial focus is within 0.1 mm of the printed drum both along and across the scan
  line, so it fits.
- Table B prints 0.800 as the thickness of element 1. That is the line above, printed twice. Table
  A, the text and the claim have 0.250.
- Which way the toroids are turned is not told. With the arcs turned about a line parallel to x,
  real rays at 30 degrees come together within 9 mm of the drum across the scan line; turned about a
  line parallel to y they miss it by 228 mm.
- The half field of 26.6 degrees belongs to the line of 9 inches that the text names.
- The table was read by an AI from the text of the patent and traced before it was taken.
