# Laser scanning lens with an uneven scan, two elements, 21.8 and 38.2 degrees

- lens: US9798138B2/table-3
- source: US9798138B2
- example: Third exemplary embodiment, Table 3 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 210
- half_field_deg: 38.2
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, from the patent "Optical scanning device, image
forming apparatus, and imaging optical element". The scan reaches farther on the side of the light
source than on the other side, and the lens shapes differ on the two sides, so that the printer can
be small.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it. y is positive on the side of the light source.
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

## System

- Object at infinity.
- Stop: 20 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 38.2 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -38.1, x: 20 | 5 | 1.529 |  |
| 2 | toroid | y: -29, x: 20 | 79.1 | air |  |
| 3 | toroid | y: -3070, x: 89.2 | 3.5 | 1.529 |  |
| 4 | toroid | y: 999, x: -45.6 | 131 | air |  |
| 5 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.387 | 6.58E-06 | -6.02E-09 | -1.18E-11 | 0 |
| 2 | -1.59 | -1.74E-06 | -9.44E-12 | -5.76E-12 | -1.56E-14 |
| 4 | -985 | -2.37E-07 | 2.26E-11 | -1.67E-15 | 5.65E-20 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -5.4E-04 | 1.55E-06 | -1.83E-09 | 0 | 0 | -3.83E-04 | 6.76E-07 | 4.45E-10 | 0 | 0 |
| 4 | 1.14E-04 | -1.13E-08 | 2.3E-12 | -3.36E-16 | 2.21E-20 | 1.18E-04 | -1E-08 | 1.59E-12 | -4.19E-16 | 1.19E-19 |

| term | surface 3 | surface 4 |
|---|---|---|
| x^1 y^0 | 0.0506 | -0.0234 |
| x^1 y^1 | 3.38E-06 | -1.16E-06 |
| x^1 y^2 | -2.91E-06 | 2.8E-06 |
| x^1 y^3 | 4.52E-09 | 1.7E-09 |
| x^1 y^4 | 5.73E-10 | -1.95E-10 |
| x^1 y^5 | -7.25E-12 | -3.16E-12 |
| x^1 y^6 | -1.55E-13 | -2.37E-14 |
| x^1 y^7 | 3.16E-15 | 7.81E-16 |
| x^1 y^8 | 8.67E-18 | 5.11E-18 |
| x^1 y^9 | -8.24E-19 | -1.19E-19 |
| x^1 y^10 | 9.24E-22 | -2.9E-21 |
| x^1 y^11 | 1.43E-23 | -6.28E-23 |
| x^1 y^12 | 2.46E-25 | 5.39E-25 |
| x^1 y^13 | 0 | 5.39E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 210 | mm | 0.84 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The scan is not symmetric to the axis of the lens: the mirror turns 19.1 degrees to the side of
  the light source and 10.9 degrees to the other side, so the light goes from -21.8 to 38.2 degrees.
  The head names the larger angle.
- The axis of the second lens is 5 mm beside the middle of its outline across the line, as the text
  says; the slanted light goes through the middle of the outline, so no shift is needed here.
- The text puts the lens axis 30 mm beside the middle of the scan line. The traced ends of the line,
  80 and 140 mm from the axis, are then both 110 mm from the middle.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -21.8 to 38.2 degrees with a ray trace that includes all terms, for a beam
  that is parallel along the scan line and has its line focus at the mirror: along the scan line the
  focus is 4.6 mm in front of the drum to 0.3 mm behind it, across it 2.5 to 5.5 mm in front of the
  drum. The beam lands 139.84 and 79.96 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.23 in the
  middle.
- The light meets the mirror slanted by 2.7 degrees across the scan line and leaves it with the same
  slant, towards negative x: at the field angle a its direction is (tan -2.7°, sin a, cos a). The
  light points form a line 4.55 to 5.11 mm beside the axis; this small bend shows that the tilting
  terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
