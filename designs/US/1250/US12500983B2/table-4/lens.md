# Laser scanning lens, two elements, half field 46.2 degrees

- lens: US12500983B2/table-4
- source: US12500983B2
- example: Third embodiment, Table 4 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 132.27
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
| 1 | toroid | y: -34.42, x: 13 | 6.7 | 1.528 |  |
| 2 | toroid | y: -21.765, x: 13 | 35.263 | air |  |
| 3 | toroid | y: -800, x: 20.1 | 3.5 | 1.528 |  |
| 4 | toroid | y: 139.423, x: -78.397 | 92.385 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 8.682E-06 | 0 | 2.298E-08 | 0 | -4.937E-11 | 0 | 2.43E-15 | 0 | 0 |
| 2 | -1.179 | 0 | 1.618E-06 | 0 | 1.062E-09 | 0 | 4.35E-11 | 0 | -8.671E-14 | 0 | 0 |
| 4 | -68.939 | -1.194E-07 | -2.313E-06 | 3.651E-11 | 1.118E-09 | 3.002E-15 | -4.272E-13 | -1.074E-17 | 1.017E-16 | 3.012E-21 | -1.086E-20 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.263E-04 | 0 | 6.079E-06 | 0 | -2.342E-08 | 0 | 4.329E-11 | 0 | -2.525E-14 | 0 | 0 |
| 3 | -0.003629 | 6.127E-04 | -2.506E-06 | 7.052E-08 | 2.136E-09 | -1.62E-10 | 1.056E-12 | 1.38E-14 | -1.462E-15 | 5.373E-17 | 3.127E-19 | -1.683E-20 |
| 4 | 0.01208 | -2.598E-04 | -1.744E-05 | -1.302E-08 | 1.457E-08 | 2.381E-10 | -7.48E-12 | -1.649E-13 | 2.155E-15 | 3.792E-17 | -2.45E-19 | -1.686E-21 |

| term | surface 1 | surface 2 | surface 3 | surface 4 |
|---|---|---|---|---|
| x^1 y^0 | 0 | 0 | 0.1222 | 0.125 |
| x^1 y^1 | 0 | 0 | 2.554E-05 | 2.026E-06 |
| x^1 y^2 | 5.904E-04 | 5.636E-04 | 9.684E-05 | 4.238E-05 |
| x^1 y^3 | 0 | 0 | 2.57E-08 | 6.133E-08 |
| x^1 y^4 | -3.626E-06 | -1.141E-06 | -1.759E-07 | -6.762E-08 |
| x^1 y^5 | 0 | 0 | -1.998E-11 | -1.011E-10 |
| x^1 y^6 | 6.318E-09 | -4.677E-09 | 1.034E-10 | 2.828E-11 |
| x^1 y^7 | 0 | 0 | 2.553E-14 | 7.097E-14 |
| x^1 y^8 | -6.274E-12 | 9.288E-12 | -2.266E-14 | -5.017E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 46.18 deg | 108 | mm | 3.55 | printed | text.md, Table 4 (effective scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Not solved: the largest angle of 46.18 degrees and the f-theta coefficient of 134 mm ask for 108
  mm at the end of the line; the light lands 105.0 mm from the middle, 3 percent less, and up to 18
  mm behind the drum there. All tables of the patent show the same difference, so it is no single
  misprint. The wide tolerance of the height covers it.
- The light comes from a lens (anamorphic lens 2 of the patent table) that is not part of this file.
  It is close to parallel along the line.
- Both faces of the second lens are tilted across the line, even on the axis (terms x^1 y^n): the
  light leaves almost straight on, and the line stays straight.
- Misprint corrected: the term x^1 y^8 of surface 3 is printed -2.966E-14 and taken as -2.266E-14.
  As printed the light leaves the straight line by 10 to 12 mm at both ends of the scan and is 37 to
  51 mm out of focus there. With the one changed digit the line is straight within 1.6 mm, and the
  focus runs like that of the lens of Table 3.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -46.18 to 46.18 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 3.8 mm in front of the drum to 17.7 mm behind it, across it 19.5 mm in front of
  the drum to 8.2 mm behind it. The beam lands 104.99 and 104.81 mm from the middle at the two ends
  of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.35 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
