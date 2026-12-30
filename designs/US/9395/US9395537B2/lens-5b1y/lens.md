# Laser scanning lens with slanted beams (4.2 degrees), two elements, half field 42.6 degrees

- lens: US9395537B2/lens-5b1y
- source: US9395537B2
- example: First embodiment, optical system LA1 with lens 5b1y, Tables 1, 2 and 5 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 210
- half_field_deg: 42.56
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a color laser printer, by Canon, from the patent US9395537B2. Four beams meet
one polygon mirror at slants of 4.2, 1.5, -1.5 and -4.2 degrees. They share the first lens; each has
its own second lens. This is the outer beam LA1.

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
- Aspheric terms and K are for positive y. A4e and so on, and Ke, are for negative y.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.
- The XY terms differ for positive and negative y: two tables.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 28 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 42.56 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -55.79, x: 800 | 8 | 1.524 |  |
| 2 | toroid | y: -36.84, x: -1000 | 67 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -703.84, x: 219.3 | 5 | 1.524 |  |
| 5 | toroid | y: 1231.91, x: -36.46 | 0 | air |  |
| 6 | coordinate break |  | 139 |  | back |
| 7 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.655 | 8.43E-07 | 2.05E-09 | -2.21E-12 | 0 |
| 2 | 0.107 | 2.08E-06 | 2.37E-09 | 1.69E-14 | 2.26E-16 |
| 5 | -1 | -3.65E-07 | 3.84E-11 | -3.08E-15 | 1.08E-19 |

Aspheric terms on the side of negative y, in place of the ones above:

| surface | A4e | A6e | A8e | A10e |
|---|---|---|---|---|
| 5 | -3.67E-07 | 3.91E-11 | -3.17E-15 | 1.13E-19 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D2e | D4e | D6e | D8e | D10e |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 9.86E-05 | -5.1E-08 | 1.81E-12 | 6E-16 | -3.76E-20 | 9.86E-05 | -5.1E-08 | 1.81E-12 | 6E-16 | -3.76E-20 |
| 5 | 7.32E-05 | -6.25E-09 | 2.14E-13 | 3.19E-16 | -2.97E-20 | 7.21E-05 | -6.22E-09 | -1.01E-13 | 4.14E-16 | -3.85E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | -8 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 8 | 0 | 0 | 0 | 0 | decenter first |

XY terms for positive y:

| term | surface 4 | surface 5 |
|---|---|---|
| x^1 y^0 | -0.0408 | 0.0904 |
| x^1 y^2 | 4.12E-06 | -6.06E-06 |
| x^1 y^4 | -2.16E-09 | 5.55E-10 |
| x^1 y^6 | 3.61E-13 | -2.18E-13 |
| x^1 y^8 | 1.16E-17 | 7.28E-17 |
| x^1 y^10 | -4.99E-21 | -6.2E-21 |
| x^1 y^12 | 4.79E-26 | -6.95E-26 |

XY terms for negative y:

| term | surface 4 | surface 5 |
|---|---|---|
| x^1 y^0 | -0.0408 | 0.0904 |
| x^1 y^2 | 8.82E-07 | -8.33E-06 |
| x^1 y^4 | -5.25E-10 | 1.45E-09 |
| x^1 y^6 | 2.3E-13 | -1.13E-13 |
| x^1 y^8 | -2.63E-17 | -3.07E-19 |
| x^1 y^10 | 2.22E-21 | 3.55E-21 |
| x^1 y^12 | -2.33E-25 | -4.37E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 210 | mm | 0.84 | printed | text.md, Table 1 (f-theta coefficient) |
| h | height y of the light point on the drum | field 42.56 deg | 156 | mm | 0.62 | printed | text.md, Table 1 (maximum image height) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1: K is printed as 6.55E+06, which no real lens can have. It is taken as -0.655
  (-6.55E-01). The light then lands 156.0 mm from the middle at 42.56 degrees, as printed, and is
  sharp along the whole line; with K = 0 or +0.655 it lands at 159 or 162 mm and is 50 to 150 mm out
  of focus.
- The second lens is shifted by 8 mm across the line ("surface eccentric distance" -8 mm), towards
  the slanted beam. The sign of the slant follows from the trace: only so is the light sharp.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -42.56 to 42.56 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 0.3 mm in front of the drum to 1.2 mm behind it, across it 1.4 mm in front of
  the drum to 3.2 mm behind it. The beam lands 156.01 and 156.08 mm from the middle at the two ends
  of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.40 in the
  middle.
- The light meets the mirror slanted by 4.2 degrees across the scan line and leaves it with the same
  slant, towards negative x: at the field angle a its direction is (tan -4.2°, sin a, cos a). The
  light points form a line 9.04 to 9.19 mm beside the axis; this small bend shows that the tilting
  terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
