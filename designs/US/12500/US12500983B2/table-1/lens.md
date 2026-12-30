# Laser scanning lens, two elements, half field 46.2 degrees

- lens: US12500983B2/table-1
- source: US12500983B2
- example: First embodiment, Table 1 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 132.75
- half_field_deg: 46.18
- wavelength_um: 0.792
- reading: AI

## Description

An f-theta lens for a compact color laser printer, by Canon, from the patent US12500983B2. The faces
of the second lens are tilted across the scan line, by an angle that changes along the line, to keep
reflections between the lenses away from the drums.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it. y is positive on the side of the light source.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve across the line, z = c x²
  / (1 + sqrt(1 - c² x²)) with c = 1/Rs(y), is added parallel to the axis.
- Refractive index is at 792 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + ...).
  The radius cell has Rs, the value on the axis.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.

## System

- Object at infinity.
- Stop: 16 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 46.18 degrees.
- Wavelengths: 0.792 um. The main one is 0.792 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -32.952, x: 13 | 6.7 | 1.528 |  |
| 2 | toroid | y: -21.329, x: 13 | 35.263 | air |  |
| 3 | toroid | y: -800, x: 16.894 | 3.5 | 1.528 |  |
| 4 | toroid | y: 144.02, x: -320.127 | 92.385 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.943 | 0 | 1.031E-05 | 0 | 5.173E-08 | 0 | -1.09E-10 | 0 | 9.182E-14 | 0 | 0 |
| 2 | -0.926 | 0 | 2.457E-06 | 0 | 1.224E-08 | 0 | 3.148E-11 | 0 | -7.942E-14 | 0 | 0 |
| 4 | -69.458 | -5.953E-08 | -2.415E-06 | -1.438E-10 | 1.183E-09 | 1.823E-13 | -4.554E-13 | -8.685E-17 | 1.084E-16 | 1.538E-20 | -1.149E-20 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.358E-04 | 0 | 4.58E-06 | 0 | -8.735E-09 | 0 | -2.814E-12 | 0 | 2.797E-14 | 0 | 0 |
| 3 | -0.004842 | 5.569E-04 | -3.947E-06 | -1.023E-07 | 5.384E-09 | -1.057E-10 | -1.923E-13 | 5.336E-14 | -1.238E-15 | 1.343E-17 | 2.885E-19 | -7.428E-21 |
| 4 | 0.08622 | 0.004785 | 1.456E-04 | 1.378E-06 | -7.318E-08 | -2.906E-09 | -4.267E-11 | -3.47E-13 | 8.913E-16 | 3.877E-16 | 1.051E-17 | 7.829E-20 |

| term | surface 2 | surface 3 | surface 4 |
|---|---|---|---|
| x^1 y^0 | 0 | 0.1222 | 0.1244 |
| x^1 y^1 | 0 | 4.661E-05 | 8.506E-05 |
| x^1 y^2 | 1.041E-04 | 4.675E-05 | 1.532E-05 |
| x^1 y^3 | 0 | -8.712E-08 | -3.439E-08 |
| x^1 y^4 | -1.543E-07 | -7.62E-08 | -1.417E-08 |
| x^1 y^5 | 0 | -9.626E-12 | -8.129E-11 |
| x^1 y^6 | -1.918E-09 | 2.892E-11 | -6.27E-12 |
| x^1 y^7 | 0 | 2.889E-14 | 4.491E-14 |
| x^1 y^8 | 4.449E-12 | -4.935E-16 | 5.761E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 46.18 deg | 108 | mm | 4.48 | printed | text.md, Table 1 (effective scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Not solved: the largest angle of 46.18 degrees and the f-theta coefficient of 134 mm ask for 108
  mm at the end of the line; the light lands 104.4 mm from the middle, 3 percent less, and up to 12
  mm behind the drum there. All tables of the patent show the same difference, so it is no single
  misprint. The wide tolerance of the height covers it.
- The light comes from a lens (anamorphic lens 2 of the patent table) that is not part of this file.
  It is close to parallel along the line.
- Both faces of the second lens are tilted across the line, even on the axis (terms x^1 y^n): the
  light leaves almost straight on, and the line stays straight.
- Table 5 prints the same lens again.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -46.18 to 46.18 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 3.2 mm in front of the drum to 12.2 mm behind it, across it 20.1 mm in front of
  the drum to 0.8 mm behind it. The beam lands 104.42 and 104.26 mm from the middle at the two ends
  of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.35 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
