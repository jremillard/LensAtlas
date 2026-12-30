# Laser scanning lens with slanted beams, two elements, half field 45.1 degrees

- lens: US12801062B2/table-6-1
- source: US12801062B2
- example: Second embodiment, first light path, Tables 4, 5 and 6-1 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 233.15
- half_field_deg: 45.09
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a color laser printer, by Canon, from the patent US12801062B2. Two beams,
slanted up and down by 2.7 degrees, share the first lens, whose last face has an upper and a lower
part; each beam then has its own second lens. This is the upper beam, which goes straight to its
second lens.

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
- The curvature across the scan line changes along it: 1/Rs(y) = 1/Rs + D1 y + D2 y² + D3 y³ + ...
  (D1 is called E1 in the patent, and so on). The radius cell has Rs, the value on the axis.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 26 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45.09 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -70.66, x: 20 | 8.2 | 1.528 |  |
| 2 | toroid | y: -42.8, x: 18.66 | 69.3 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -4000, x: 36 | 4.3 | 1.528 |  |
| 5 | toroid | y: 347.2, x: -145.8 | 0 | air |  |
| 6 | coordinate break |  | 125.2 |  | back |
| 7 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.84 | -8.279E-07 | 6.693E-09 | -5.668E-12 | 1.627E-15 |
| 2 | -0.5308 | -3.075E-07 | 1.674E-09 | 1.147E-12 | -1.2E-15 |
| 5 | -86.36 | -2.029E-07 | 1.634E-11 | -9.586E-16 | 2.624E-20 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.074E-05 | 0 | 7.575E-09 | 0 | -2.732E-11 | 0 | -1.377E-14 | 0 | 3.289E-17 |
| 4 | 0 | -8.693E-07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 3.414E-07 | 1.764E-06 | -3.306E-09 | -3.165E-10 | 1.363E-12 | 3.231E-14 | -2.056E-16 | -2.12E-18 | 1.015E-20 | 6.916E-23 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | -5.03 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 5.03 | 0 | 0 | 0 | 0 | decenter first |

| term | surface 2 | surface 4 | surface 5 |
|---|---|---|---|
| x^1 y^0 | -0.00316 | -0.102 | 0.02178 |
| x^1 y^1 | 0 | -1.693E-04 | -1.586E-04 |
| x^1 y^2 | 5.002E-05 | -1.359E-05 | -2.437E-05 |
| x^1 y^3 | 0 | 1.172E-07 | 1.054E-07 |
| x^1 y^4 | 0 | 1.554E-09 | 3.596E-09 |
| x^1 y^5 | 0 | -1.62E-11 | -1.352E-11 |
| x^1 y^6 | 0 | 2.9E-13 | -3.411E-13 |
| x^1 y^7 | 0 | 1.196E-15 | 9.645E-16 |
| x^1 y^8 | 0 | -1.79E-17 | 6.531E-17 |
| x^1 y^9 | 0 | -1.503E-20 | -4.354E-21 |
| x^1 y^10 | 0 | -8.145E-22 | -4.321E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45.09 deg | 163 | mm | 0.65 | printed | text.md, Table 4 (half of the scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The beam comes from a lens (surfaces 3 and 4 of the patent table) that is not part of this file.
  From its printed radii and its phase function the beam aims at a point about 2190 mm behind the
  mirror along the line, and it has its line focus close to the mirror. With this the light is sharp
  on the drum over the whole line.
- The slant of 2.7 degrees and the shift of the second lens (5.03 mm, from the printed coordinates
  of its vertex) are in the patent. x of this file is minus z of the patent, because the light runs
  towards minus X there; the trace gives a straight and sharp line only so.
- Some rows of the table have lost an empty cell; their values belong to the last column, as the
  other embodiments show.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -45.09 to 45.09 degrees with a ray trace that includes all terms, for a
  beam that is aimed at a point 2190 mm behind the mirror along the scan line and has its line focus
  at the mirror: along the scan line the focus is 0.7 to 1.8 mm behind the drum, across it 0.2 to
  0.8 mm behind the drum. The beam lands 162.94 and 162.87 mm from the middle at the two ends of the
  line.
- Across the line the drum is the image of the mirror face with a magnification of 1.22 in the
  middle.
- The light meets the mirror slanted by 2.7 degrees across the scan line and leaves it with the same
  slant, towards negative x: at the field angle a its direction is (tan -2.7°, sin a, cos a). The
  light points form a line 3.50 to 3.54 mm beside the axis; this small bend shows that the tilting
  terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
