# Single-element laser scanning lens with toric aspheres, f 100 mm

- lens: US5673137A/embodiment-6
- source: US5673137A
- example: Sixth embodiment, table 6
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic lens that keeps a laser spot sharp and at even speed over the whole width of a
page, by Fuji Photo Film. Both faces are aspheric along the scan line and strongly curved across it.
A hollow cylinder mirror behind the lens finishes the picture across the scan line, so that a tilted
facet of the turning mirror does no harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve along the scan line is
  turned about an axis parallel to the scan line. The patent does not say this; with it the focus
  across the scan line changes as little as printed.

## System

- Object at infinity.
- Stop: 19.342 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 68.522, x: -19.941 | 7.148 | 1.52540 | element 1, asphere |
| 2 | toroid | y: -217.167, x: -27.321 | 96.947 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.635426 | -2.64237E-05 | 4.81462E-08 | -4.58557E-11 | 1.68908E-14 |
| 2 | 48.185258 | -1.41611E-05 | 5.55812E-09 | 1.32085E-11 | -1.32668E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.5 | printed | table 6 |
| h | height of the chief ray on the paper along the scan line | mirror 19.342 mm in front of surface 1, beam at 48 deg | 83.78 | mm | 2 | printed | f times angle, table 6; printed error of this rule: 1.47 % |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens-shaped mirror that follows is left out of the table: a cylinder mirror 35.931 mm behind
  the lens, flat along the scan line and hollow across it with a radius of 85.495 mm; from it 61.016
  mm to the paper. The last thickness here is the sum of both distances. Without this mirror the
  light comes to a focus along the scan line only.
- Across the scan line the mirror is needed too. The patent does not print how far the mirror folds
  the light. With the light turned by about 88 degrees at the mirror, the facet of the scanning
  mirror is imaged sharply onto the paper; this was calculated, and it is the same angle for all
  nine examples.
- Several digits 1 are printed as the letter l. They are read as 1.
- Check over the scan up to 48 degrees: along the scan line the focus lies between -0.97 and -0.21
  mm from the paper; the patent prints 0.78 mm for this curvature of field. The spot is at 85.34 mm
  at the end; focal length times angle is 83.78.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
