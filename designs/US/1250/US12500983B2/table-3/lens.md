# Laser scanning lens, two elements, half field 46.2 degrees

- lens: US12500983B2/table-3
- source: US12500983B2
- example: Second embodiment, Table 3 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 132.42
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
| 1 | toroid | y: -34.167, x: 13 | 6.7 | 1.528 |  |
| 2 | toroid | y: -21.678, x: 13 | 35.263 | air |  |
| 3 | toroid | y: -800, x: 23.647 | 3.5 | 1.528 |  |
| 4 | toroid | y: 138.951, x: -49.374 | 92.385 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.679 | 0 | 7.038E-06 | 0 | 2.36E-08 | 0 | -5.712E-11 | 0 | 8.294E-15 | 0 | 0 |
| 2 | -1.061 | 0 | 2.828E-06 | 0 | 4.345E-09 | 0 | 3.708E-11 | 0 | -8.422E-14 | 0 | 0 |
| 4 | -68.124 | -1.023E-07 | -2.328E-06 | -3.161E-11 | 1.131E-09 | 4.021E-14 | -4.351E-13 | -1.38E-17 | 1.04E-16 | 2.135E-21 | -1.107E-20 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.892E-04 | 0 | 4.864E-06 | 0 | -1.65E-08 | 0 | 2.665E-11 | 0 | -1.267E-14 | 0 | 0 |
| 3 | -0.004 | 7.283E-04 | -4.008E-06 | 1.121E-07 | 8.167E-10 | -2.397E-10 | 4.603E-12 | 1.015E-13 | -3.681E-15 | 4.736E-17 | 6.333E-19 | -1.958E-20 |
| 4 | 0.007 | -1.405E-04 | -7.591E-06 | 4.467E-08 | 5.574E-09 | 5.865E-11 | -3.988E-12 | -7.628E-14 | 1.813E-15 | 2.266E-17 | -3.15E-19 | -1.139E-21 |

| term | surface 2 | surface 3 | surface 4 |
|---|---|---|---|
| x^1 y^0 | 0 | 0.1222 | 0.1239 |
| x^1 y^1 | 0 | 1.05E-05 | 3.144E-05 |
| x^1 y^2 | 1.423E-04 | 8.238E-05 | 3.921E-05 |
| x^1 y^3 | 0 | -5.448E-08 | -1.635E-08 |
| x^1 y^4 | -3.019E-07 | -1.271E-07 | -4.858E-08 |
| x^1 y^5 | 0 | -9.715E-11 | -1.158E-10 |
| x^1 y^6 | -1.535E-09 | 6.32E-11 | 1.667E-11 |
| x^1 y^7 | 0 | 5.118E-14 | 4.528E-14 |
| x^1 y^8 | 3.51E-12 | -1.734E-14 | -4.154E-15 |
| x^1 y^9 | 0 | -5.088E-18 | -3.476E-18 |
| x^1 y^10 | 0 | 2.107E-18 | 4.964E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 46.18 deg | 108 | mm | 3.83 | printed | text.md, Table 3 (effective scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Not solved: the largest angle of 46.18 degrees and the f-theta coefficient of 134 mm ask for 108
  mm at the end of the line; the light lands 104.9 mm from the middle, 3 percent less, and up to 13
  mm behind the drum there. All tables of the patent show the same difference, so it is no single
  misprint. The wide tolerance of the height covers it.
- The light comes from a lens (anamorphic lens 2 of the patent table) that is not part of this file.
  It is close to parallel along the line.
- Both faces of the second lens are tilted across the line, even on the axis (terms x^1 y^n): the
  light leaves almost straight on, and the line stays straight.
- A dust glass, 1.8 mm thick and inclined by 9.6 degrees, stands in front of the drum in the patent.
  It is left out here; it would move the focus by about 0.6 mm.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -46.18 to 46.18 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 3.8 mm in front of the drum to 12.8 mm behind it, across it 19.1 mm in front of
  the drum to 17.1 mm behind it. The beam lands 104.93 and 104.81 mm from the middle at the two ends
  of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.34 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
