# Laser scanning lens for a color printer, 200 mm, beam inclined by 3.43 degrees

- lens: US6771406B2/table-2
- source: US6771406B2
- example: Table 2 in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, freeform XY polynomial, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 30.9
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens by Pentax for a color laser printer with four drums. Four laser beams meet one
turning mirror at different inclinations and share the two front lenses; each has a rear lens of its
own in front of its drum. This is the path of the first and fourth (the outer two of the four
beams). The rear lens is shifted and has a face without an axis of symmetry, so that the scan line
stays straight. From the patent "Scanning optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- y is along the scan line, x across it. The patent calls the direction across z.
- A coordinate break moves the axes for everything after it.
- Surface 6: a sphere with the printed radius plus the XY polynomial, z = sphere + sum of the
  coefficients times x^m y^n.

## System

- Object at infinity. That is along the scan line (y). Across it (x) the object is a line on the
  turning mirror, 33 in front of surface 1.
- Stop: 33 in front of surface 1. It is the turning mirror.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 30.9 degrees. The scan width is 216 mm.
- Image plane: at the printed distance.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -72.4 | 5 | 1.48617 | element 1, asphere |
| 2 | even asphere | -66 | 2 | air | asphere |
| 3 | sphere | infinity | 10 | 1.51072 | element 2 |
| 4 | sphere | -121.4 | 108 | air |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | -817.4 | 5 | 1.48617 | element 3 |
| 7 | sphere | -1171 | 90 | air |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 6.657E-06 | 6.491E-11 |
| 2 | 0 | 5.582E-06 | 6.714E-10 |

| term | surface 6 |
|---|---|
| K | 0 |
| x^0 y^4 | 1.128E-07 |
| x^0 y^6 | -9.157E-12 |
| x^0 y^8 | 5.189E-16 |
| x^1 y^0 | 0.0195 |
| x^1 y^2 | 3.14E-07 |
| x^1 y^4 | -1.6E-10 |
| x^2 y^0 | 0.01713 |
| x^2 y^2 | -5.098E-07 |
| x^2 y^4 | 1.642E-11 |
| x^4 y^0 | 4.244E-06 |
| x^4 y^2 | -3.703E-10 |
| x^6 y^0 | 1.194E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 6.08 | 0 | 0 | 0 | 0 | decenter first |
| 8 | -6.08 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The beam comes from the turning mirror, 33 in front of surface 1, and is inclined by 3.43 degrees
  across the scan line; it meets the mirror on the axis of the front lenses. The rear lens is
  shifted by 6.08 across the scan line (DECZ in the patent), so the beam goes through it near its
  middle.
- The patent gives the part in front of the mirror too: a cylindrical lens (index 1.51072, thickness
  4, radius 51 across the scan line on its front face, second face flat) 97 in front of the mirror.
  It is not part of the prescription here.
- Rays were traced in space at scan angles of 0, 10, 20 and 30 degrees. They land at 0.00, 34.89,
  69.79, 104.75 mm along the line; 200 mm times the angle gives 0.00, 34.91, 69.81, 104.72 mm.
  Across the line they land at 8.59, 8.58, 8.56, 8.54 mm, so the line is straight. The focus lies
  0.0, 0.4, 0.0, 0.1 mm behind the drum along the line and 0.6, 0.6, 0.5, -0.0 mm across it.
- The table was read by an AI from the text of the patent and traced before it was taken.
