# Laser scanning lens with slanted beams, two elements, half field 45.1 degrees

- lens: US10539902B2/table-3
- source: US10539902B2
- example: First embodiment, Table 3 in text.md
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
| 1 | toroid | y: -39.866, x: 13 | 6.7 | 1.524 |  |
| 2 | toroid | y: -26.253, x: 11.268 | 56.3 | air |  |
| 3 | toroid | y: -10000, x: 60.676 | 3.5 | 1.524 |  |
| 4 | toroid | y: 228.41, x: -31.725 | 84.5 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.065 | 9.292E-06 | 3.11E-08 | -1.025E-10 | 1.31E-13 | 0 |
| 2 | -2.866 | -1.398E-05 | 2.362E-08 | -2.189E-11 | -2.171E-14 | 0 |
| 4 | -54.62 | -5.399E-07 | 1.054E-10 | -1.701E-14 | 1.722E-18 | -7.826E-23 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e | A12e |
|---|---|---|---|---|---|
| 2 | -1.412E-05 | 2.454E-08 | -2.394E-11 | -1.979E-14 | 0 |
| 4 | -5.411E-07 | 1.067E-10 | -1.777E-14 | 1.89E-18 | -9.085E-23 |

Change of the radius across the scan line:

| surface | D1 | D2 | D4 | D6 | D8 |
|---|---|---|---|---|---|
| 2 | 1.455E-04 | -1.686E-04 | -4.846E-07 | 1.156E-09 | 0 |
| 3 | 0 | 4.47E-04 | -4.827E-08 | -2.372E-12 | 2.304E-15 |
| 4 | 2.169E-04 | 3.483E-05 | 5.55E-09 | -3.405E-12 | 2.138E-16 |

| term | surface 2 | surface 3 | surface 4 |
|---|---|---|---|
| x^1 y^0 | 0.03845 | -0.09462 | 0.0855 |
| x^1 y^1 | -9.266E-06 | -3.547E-04 | -3.581E-04 |
| x^1 y^2 | -8.686E-05 | -2.849E-06 | -3.393E-05 |
| x^1 y^3 | 0 | 5.463E-08 | 7.297E-08 |
| x^1 y^4 | 0 | -1.278E-09 | 9.985E-09 |
| x^1 y^5 | 0 | -2.873E-12 | -1.851E-11 |
| x^1 y^6 | 0 | 1.077E-12 | -2.695E-12 |
| x^1 y^7 | 0 | -2.305E-15 | 1.912E-15 |
| x^1 y^8 | 0 | 2.333E-16 | 7.635E-16 |
| x^1 y^9 | 0 | 1.496E-19 | -2.569E-19 |
| x^1 y^10 | 0 | -2.586E-20 | -4.568E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 146 | mm | 5.49 | printed | text.md, Table 3 (f-theta coefficient) |
| h | height y of the light point on the drum | field 45.1 deg | 115 | mm | 0.46 | printed | text.md, Table 3 (half of the scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The slant is 3 degrees, as printed; its direction follows from the trace: only so does the light
  land 115 mm from the middle at 45.1 degrees, sharp along the whole line.
- The table prints 22.6 degrees as the largest angle. That is the turn of the mirror; the light
  turns by 45.1 degrees, as the later patent US10761450B2 prints for the same lens. The size of the
  polygon and the place of its axis (5.74 and 4.26 mm) are taken from there too.
- Surface 4, A12 for positive y: the text of table 3 lost the power of ten. The number is taken from
  table 6, which has the same lens for the beam from the other side.
- Across the line the light at the two ends comes together about 10 mm in front of the drum.
- Table 6 has the same lens again for the beam slanted to the other side. There all tilting terms
  have the other sign.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -45.1 to 45.1 degrees with a ray trace that includes all terms, for a beam
  that is parallel along the scan line and has its line focus at the mirror: along the scan line the
  focus is 0.2 to 0.8 mm behind the drum, across it 0.1 to 11.6 mm in front of the drum. The beam
  lands 114.89 and 114.88 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 0.96 in the
  middle.
- The light meets the mirror slanted by 3 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 3°, sin a, cos a). The light
  points form a line 6.50 to 8.42 mm beside the axis; this small bend shows that the tilting terms
  are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
