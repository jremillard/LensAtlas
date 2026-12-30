# Laser scanning lens, two elements, half field 46.2 degrees

- lens: US12500983B2/table-2
- source: US12500983B2
- example: Comparative example, Table 2 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 132.88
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
| 1 | toroid | y: -37.25, x: 13 | 6.7 | 1.528 |  |
| 2 | toroid | y: -22.861, x: 13 | 35.263 | air |  |
| 3 | toroid | y: -800, x: 30.334 | 3.5 | 1.528 |  |
| 4 | toroid | y: 149.389, x: -33.706 | 92.385 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.727 | 0 | 2.402E-06 | 0 | 8.392E-08 | 0 | -1.736E-10 | 0 | 1.54E-13 | 0 | 0 |
| 2 | -0.878 | 0 | -3.158E-07 | 0 | 1.482E-08 | 0 | 4.441E-11 | 0 | -1.002E-13 | 0 | 0 |
| 4 | -65.422 | -1.001E-07 | -2.286E-06 | -1.763E-11 | 1.09E-09 | 5.313E-14 | -4.117E-13 | -1.841E-17 | 1.001E-16 | 2.646E-21 | -1.104E-20 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.68E-04 | 0 | 4.948E-06 | 0 | -2.195E-08 | 0 | 3.538E-11 | 0 | -1.458E-14 | 0 | 0 |
| 3 | -0.009367 | 0.001441 | -2.391E-05 | 9.863E-07 | -1.008E-08 | -7.281E-10 | 3.1E-11 | -9.319E-13 | -1.286E-14 | 9.672E-16 | -1.093E-18 | -1.791E-19 |
| 4 | 0.009225 | -4.1E-04 | -1.336E-05 | 7.357E-07 | 1.277E-08 | -7.738E-10 | -6.428E-12 | 5.834E-13 | 1.505E-15 | -2.618E-16 | -1.204E-19 | 4.662E-20 |

| term | surface 3 | surface 4 |
|---|---|---|
| x^1 y^0 | 0.1222 | 0.08894 |
| x^1 y^1 | 3.172E-05 | 7.615E-05 |
| x^1 y^2 | 5.879E-05 | 4.315E-05 |
| x^1 y^3 | -1.085E-07 | -9.032E-08 |
| x^1 y^4 | -2.96E-08 | -5.956E-09 |
| x^1 y^5 | 1.175E-10 | 7.432E-11 |
| x^1 y^6 | 4.985E-11 | 2.577E-11 |
| x^1 y^7 | -1.595E-14 | 0 |
| x^1 y^8 | -7.408E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 46.18 deg | 108 | mm | 3.71 | printed | text.md, Table 2 (effective scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Not solved: the largest angle of 46.18 degrees and the f-theta coefficient of 134 mm ask for 108
  mm at the end of the line; the light lands 105.1 mm from the middle, 3 percent less, and up to 17
  mm behind the drum there. All tables of the patent show the same difference, so it is no single
  misprint. The wide tolerance of the height covers it.
- The light comes from a lens (anamorphic lens 2 of the patent table) that is not part of this file.
  It is close to parallel along the line.
- Both faces of the second lens are tilted across the line, even on the axis (terms x^1 y^n): the
  light leaves almost straight on, and the line stays straight.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -46.18 to 46.18 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 3.6 mm in front of the drum to 17.3 mm behind it, across it 19.2 mm in front of
  the drum to 37.5 mm behind it. The beam lands 105.06 and 104.91 mm from the middle at the two ends
  of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.32 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
