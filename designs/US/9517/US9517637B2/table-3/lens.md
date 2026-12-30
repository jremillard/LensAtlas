# Laser scanning lens with slanted beams, two elements, half field 47.2 degrees

- lens: US9517637B2/table-3
- source: US9517637B2
- example: Fourth embodiment, Table 3 in text.md
- type: laser scanning lens
- elements: 3
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 189.36
- half_field_deg: 47.167
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a color laser printer, by Canon, from the patent "Imaging optical element and
optical scanning apparatus including the same". Several beams meet the polygon mirror slanted from
above and below, so that one mirror serves all colors; the second lens has a face that tilts along
the line to keep the lines straight and the spots round.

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
  The radius cell has Rs, the value on the axis. D2s and so on are for positive y, D2e and so on for
  negative y.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.
- The XY terms differ for positive and negative y: two tables.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 30 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 47.167 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -125.36, x: 50 | 10 | 1.52397 |  |
| 2 | toroid | y: -52.7439, x: 50 | 31.5 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -410.321, x: 75.4378 | 6.5 | 1.52397 |  |
| 5 | toroid | y: -1333.8, x: -35.8999 | 0 | air |  |
| 6 | coordinate break |  | 82.2 |  | back |
| 7 | sphere | infinity | 1 | 1.51052 | dust cover glass |
| 8 | sphere | infinity | 70.75 | air |  |
| 9 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.59437 | -1.28176E-06 | 1.79257E-10 | 0 | 0 |
| 2 | -1.44728 | -7.84072E-07 | 1.25268E-10 | -4.48618E-13 | 1.5934E-16 |
| 4 | 3.88084 | 6.7875E-08 | -3.4911E-11 | 0 | 0 |
| 5 | 317.881 | -4.81076E-07 | 3.47898E-11 | -3.45206E-15 | -4.51342E-19 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 5.49938E-04 | -4.67265E-08 | 1.83114E-10 | -1.17123E-13 | 3.63256E-17 | 7.1837E-04 | 2.60413E-07 | 1.47221E-10 | -1.7841E-14 | 1.98794E-17 |
| 5 | 7.99535E-06 | 1.69514E-08 | -1.15805E-11 | -2.09852E-16 | 3.42372E-19 | -9.30317E-05 | 3.16405E-08 | -1.10241E-11 | 2.45975E-15 | -2.7364E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 3.7 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -3.7 | 0 | 0 | 0 | 0 | decenter first |

XY terms for positive y:

| term | surface 4 | surface 5 |
|---|---|---|
| x^1 y^0 | 0.0201101 | -0.085324 |
| x^1 y^2 | 7.90851E-06 | 2.44003E-05 |
| x^1 y^4 | 3.15024E-09 | -4.55838E-09 |
| x^1 y^6 | -1.20146E-12 | 1.75237E-12 |
| x^1 y^8 | -1.80945E-16 | -6.72586E-16 |
| x^1 y^10 | 5.48224E-20 | 7.31189E-20 |
| x^3 y^1 | 0 | -5.64074E-06 |
| x^3 y^2 | 0 | 1.63665E-08 |
| x^3 y^3 | 0 | 9.27587E-10 |
| x^3 y^4 | 0 | -4.76251E-12 |

XY terms for negative y:

| term | surface 4 | surface 5 |
|---|---|---|
| x^1 y^0 | 0.0201101 | -0.085324 |
| x^1 y^2 | 1.86999E-05 | 3.18385E-05 |
| x^1 y^4 | -3.68692E-09 | -7.59743E-09 |
| x^1 y^6 | -6.97235E-13 | 8.73412E-13 |
| x^1 y^8 | -9.48843E-17 | -2.96575E-16 |
| x^1 y^10 | 2.1466E-20 | 1.06073E-20 |
| x^3 y^1 | 0 | -5.64074E-06 |
| x^3 y^2 | 0 | 1.63665E-08 |
| x^3 y^3 | 0 | 9.27587E-10 |
| x^3 y^4 | 0 | -4.76251E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the image of a parallel beam along the scan line | field 0 deg | 70.75 | mm | 0.88 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The shift of the second lens across the line is not told for this embodiment. It is taken as 3.7
  mm: the slanted beam then goes through the middle of the lens, and the light is sharp over the
  whole line, as in the first two embodiments where 4.0 mm is printed. The upper half of the lens
  (62au, 62bu) is given here; the lower half is its mirror image for the beams from the other side.
- The dust cover glass in front of the drum is part of the table.
- The center of the polygon is printed at +4.008 mm on the side of negative field angles; this fits
  with the light coming from the side of negative y.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -47.167 to 47.167 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 0.0 to 0.7 mm behind the drum, across it 2.6 to 3.8 mm behind the drum. The beam
  lands 155.71 and 155.69 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 2.25 in the
  middle.
- The light meets the mirror slanted by 3 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 3°, sin a, cos a). The light
  points form a line 3.64 to 3.79 mm beside the axis; this small bend shows that the tilting terms
  are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
