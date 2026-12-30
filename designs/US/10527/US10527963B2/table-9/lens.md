# Laser scanning lens for one half of the page, two elements, scan from -6.5 to 72 degrees

- lens: US10527963B2/table-9
- source: US10527963B2
- example: Second embodiment, imaging elements 611 and 612, Tables 7, 8 and 9 in text.md (Tables 11, 15 and 17 have the same lens)
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 73.26
- half_field_deg: 72
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a small laser printer, by Canon, from the patent US10527963B2. Two such lenses
stand side by side, each scans one half of the page, and one polygon mirror serves both at the same
time.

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
- The curvature across the scan line changes along it. For surfaces 2 and 4: 1/Rs(y) = 1/Rs + D1 y +
  D2 y² + D4 y⁴ + ... For surface 5: Rs(y) = Rs (1 + D1 y + D2 y² + D4 y⁴ + ...). (D is called E in
  the patent.) The radius cell has Rs, the value on the axis.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 10 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 72 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 144, x: 1000 | 6.9 | 1.524 |  |
| 2 | toroid | y: -41.7, x: 79.4 | 3.2 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -96.5, x: 1710 | 3.5 | 1.524 |  |
| 5 | toroid | y: -169, x: -7.53 | 0 | air |  |
| 6 | coordinate break |  | 66 |  | back |
| 7 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1710 | -6.49E-05 | 1.74E-07 | -2.74E-10 | 2.17E-13 | -6.16E-17 |
| 2 | 1.61 | -2.43E-05 | -9.15E-09 | -5.98E-11 | 8.77E-14 | -1.1E-18 |
| 4 | -1.76 | -2.88E-07 | 2.18E-10 | 6.7E-15 | 0 | 0 |
| 5 | -20.3 | -3.49E-06 | 6.54E-10 | -5.39E-13 | 0 | 0 |

Change of the radius across the scan line:

| surface | D1 | D2 | D4 | D6 | D8 |
|---|---|---|---|---|---|
| 2 | -0.00657 | 4.01E-04 | -1.33E-06 | 1.88E-09 | -1.23E-12 |
| 4 | 9.25E-06 | 3.37E-06 | 9.79E-10 | 0 | 0 |
| 5 | 0.0226 | 0.00182 | -1.71E-06 | 1.13E-09 | -4.03E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0.45 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -0.45 | 0 | 0 | 0 | 0 | decenter first |

| term | surface 4 | surface 5 |
|---|---|---|
| x^1 y^0 | 0.0403 | -0.0107 |
| x^1 y^1 | -5.1E-04 | 0.00131 |
| x^1 y^2 | 5.46E-05 | 2.13E-05 |
| x^1 y^4 | -1.49E-08 | 4.73E-10 |
| x^4 y^0 | 0.00139 | 0.00191 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 73.26 | mm | 0.29 | printed | text.md, Table 7 (imaging coefficient K) |
| h1 | height y of the light point on the drum | field 72 deg | 100 | mm | 1.03 | printed | text.md, Table 8 (printing area) |
| h2 | height y of the light point on the drum | field -6.45 deg | -8.296 | mm | 0.09 | printed | text.md, Table 8 (printing area) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The scan is not symmetric: the light goes from -6.45 to 72 degrees. The head names the larger
  angle.
- The text gives 1/Rs(y) = 1/Rs + sum of E y^n for all faces. Surface 5 does not work so; with Rs(y)
  = Rs (1 + sum of E y^n) the light comes together within 3 mm of one plane over the whole line up
  to 58 degrees.
- Surface 4 (first face of element 612): E1, E2 and E4 are printed as -9.25E+06, -3.37E+06 and
  9.79E+02. Such numbers are impossible. They are taken as +9.25E-06, +3.37E-06 and 9.79E-10 (a
  power of ten lower by 12). The signs of E1 and E2 differ from table to table in the patent; these
  give the most even focus.
- The second element is shifted by 0.45 mm across the line, as printed, towards the slanted beam
  (1.5 degrees, from the printed coordinates of the light path).
- Table 15 prints some numbers of the same lens differently (radius -1.11, +41.7); they are
  misprints.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -6.45 to 72 degrees with a ray trace that includes all terms, for a beam
  that is parallel along the scan line and has its line focus at the mirror: along the scan line the
  focus is 4.2 mm in front of the drum to 0.5 mm behind it, across it 6.7 mm in front of the drum to
  6.1 mm behind it. The beam lands 99.14 and 8.22 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 2.92 in the
  middle.
- The light meets the mirror slanted by 1.5 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 1.5°, sin a, cos a). The
  light points form a line 0.32 to 0.56 mm beside the axis; this small bend shows that the tilting
  terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
