# Laser scanning lens with slanted beams, two elements, half field 45.1 degrees

- lens: US10539902B2/table-2
- source: US10539902B2
- example: First embodiment, Table 2 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 146
- half_field_deg: 45.1
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a compact laser printer, by Canon, from the patent US10539902B2. The beams meet
the polygon mirror slanted by 3 degrees; the faces tilt along the line to keep the line straight and
the spots round.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it. y is positive on the side opposite to the light source.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve across the line, z = c x²
  / (1 + sqrt(1 - c² x²)) with c = 1/Rs(y), is added parallel to the axis.
- Refractive index is at 790 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + ...).
  The radius cell has Rs, the value on the axis.
- Aspheric terms and K are for positive y. A4e and so on, and Ke, are for negative y.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.

## System

- Object at infinity.
- Stop: 17 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45.1 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -49.912, x: 13 | 6.7 | 1.524 |  |
| 2 | toroid | y: -30.37, x: 22.244 | 72.3 | air |  |
| 3 | toroid | y: -10000, x: 22.604 | 3.5 | 1.524 |  |
| 4 | toroid | y: 279.878, x: -1000 | 68.5 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3.517 | 8.144E-06 | 1.731E-08 | -6.571E-11 | 8.472E-14 | 0 |
| 2 | -3.284 | -1.046E-05 | 1.703E-08 | -2.092E-11 | -8.007E-15 | 0 |
| 4 | -53.67 | -3.311E-07 | 4.279E-11 | -4.922E-15 | 3.461E-19 | -1.034E-23 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e | A12e |
|---|---|---|---|---|---|
| 2 | -1.05E-05 | 1.749E-08 | -2.257E-11 | -6.096E-15 | 0 |
| 4 | -3.335E-07 | 4.318E-11 | -4.88E-15 | 3.327E-19 | -9.723E-24 |

Change of the radius across the scan line:

| surface | D1 | D2 | D4 | D6 | D8 |
|---|---|---|---|---|---|
| 2 | -1.642E-04 | -0.001204 | 1.538E-06 | -9.773E-10 | 0 |
| 3 | 9.474E-05 | 8.693E-05 | -4.848E-09 | 1.645E-13 | -2.038E-17 |

| term | surface 2 | surface 3 | surface 4 |
|---|---|---|---|
| x^1 y^0 | 0.08101 | -0.1683 | 0.02737 |
| x^1 y^1 | -1.262E-06 | -2.48E-04 | -2.605E-04 |
| x^1 y^2 | -9.13E-05 | 6.372E-06 | -1.325E-05 |
| x^1 y^3 | -9.91E-08 | 4.718E-08 | 4.429E-08 |
| x^1 y^4 | 1.107E-08 | -2.7E-09 | 5.426E-10 |
| x^1 y^5 | 0 | -5.354E-28 | 2.061E-28 |
| x^1 y^6 | 0 | 3.256E-14 | -3.757E-13 |
| x^1 y^7 | 0 | 8.193E-16 | 3.438E-16 |
| x^1 y^8 | 0 | 1.575E-16 | 1.071E-16 |
| x^1 y^9 | 0 | -2.174E-20 | 6.387E-20 |
| x^1 y^10 | 0 | -3.849E-21 | 6.178E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 146 | mm | 3.83 | printed | text.md, Table 2 (f-theta coefficient) |
| h | height y of the light point on the drum | field 45.1 deg | 115 | mm | 0.46 | printed | text.md, Table 2 (half of the scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The slant is 3 degrees, as printed; its direction follows from the trace: only so does the light
  land 115 mm from the middle at 45.1 degrees, sharp along the whole line.
- The table prints 22.6 degrees as the largest angle. That is the turn of the mirror; the light
  turns by 45.1 degrees, as the later patent US10761450B2 prints for the same lens. The size of the
  polygon and the place of its axis (5.74 and 4.26 mm) are taken from there too.
- Across the line the light comes together 11 to 14 mm in front of the drum over the whole line. A
  radius of about 25 mm for surface 3 in place of 22.604 mm would bring it to the drum, but all
  tables of the patent family print 22.604, so it is kept. The later patents print the tilting terms
  (x^1 y^n) of surface 2 with other signs against those of surfaces 3 and 4; the signs here are
  those of this patent.
- Table 5 has the same lens again for the beam slanted to the other side. There the signs of the
  tilting terms are turned only for surface 2.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -45.1 to 45.1 degrees with a ray trace that includes all terms, for a beam
  that is parallel along the scan line and has its line focus at the mirror: along the scan line the
  focus is 0.3 to 1.8 mm behind the drum, across it 9.0 to 13.6 mm in front of the drum. The beam
  lands 114.85 and 114.85 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 0.78 in the
  middle.
- The light meets the mirror slanted by 3 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 3°, sin a, cos a). The light
  points form a line 6.41 to 7.76 mm beside the axis; this small bend shows that the tilting terms
  are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
