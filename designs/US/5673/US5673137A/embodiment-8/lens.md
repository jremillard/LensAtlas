# Single-element laser scanning lens with toric aspheres, f 100 mm

- lens: US5673137A/embodiment-8
- source: US5673137A
- example: Eighth embodiment, table 8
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
- Stop: 21.445 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 149.77, x: -21.996 | 11.914 | 1.52540 | element 1, asphere |
| 2 | toroid | y: -78.714, x: -34.817 | 97.261 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -157.454487 | -5.56788E-06 | 7.61319E-09 | -4.53461E-12 | 1.42388E-15 |
| 2 | 2.152475 | -4.42872E-06 | 2.67526E-09 | -1.6585E-12 | 1.70761E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.5 | printed | table 8 |
| h | height of the chief ray on the paper along the scan line | mirror 21.445 mm in front of surface 1, beam at 48 deg | 83.78 | mm | 2 | printed | f times angle, table 8; printed error of this rule: 1.35 % |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 8 prints the term a4 of surface 2 as -1.7076l E-15. The sign must be positive: then the
  focus stays within 0.2 mm of the paper along the whole scan, and the printed curvature of field is
  0.22 mm; as printed it runs away by 74 mm at the edge.
- Table 8 prints the index as 1.2540. The other tables have 1.52540, and it gives the printed focal
  length.
- The lens-shaped mirror that follows is left out of the table: a cylinder mirror 32.299 mm behind
  the lens, flat along the scan line and hollow across it with a radius of 90.635 mm; from it 64.962
  mm to the paper. The last thickness here is the sum of both distances. Without this mirror the
  light comes to a focus along the scan line only.
- Across the scan line the mirror is needed too. The patent does not print how far the mirror folds
  the light. With the light turned by about 88 degrees at the mirror, the facet of the scanning
  mirror is imaged sharply onto the paper; this was calculated, and it is the same angle for all
  nine examples.
- Several digits 1 are printed as the letter l. They are read as 1.
- Check over the scan up to 48 degrees: along the scan line the focus lies between -0.07 and +0.07
  mm from the paper; the patent prints 0.22 mm for this curvature of field. The spot is at 84.90 mm
  at the end; focal length times angle is 83.78.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
