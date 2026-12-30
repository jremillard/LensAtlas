# Laser scanning optics with two reflections at one polygon, Table 1

- lens: US6445483B1/table-1
- source: US6445483B1
- example: Tables 1 and 2, in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere, even asphere, tilted and decentered, toroid or cylinder
- materials: refractive index
- configurations: 5
- object: finite
- half_field_deg: 24
- wavelength_um: 0.67
- reading: AI

## Description

The whole way of the light in a fast laser printer by Seiko Epson, from the laser to the drum. The
light meets the turning polygon twice: a small beam falls on a first face, lenses and mirrors lead
it back to a second face, and there the beam follows the turning face. So the faces can be small,
the polygon can have many of them, and it writes more lines with each turn.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. Across the scan line the radius is
  measured in the plane that contains the normal of the curve along the scan line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Refractive index is at 670 nm, the wavelength of the laser.

## System

- Object: 7.28245 in front of surface 1.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.18
  at the object for drawings.
- Field: not given in the lens table. See the notes. See the positions.
- Wavelengths: 0.67 um. The main one is 0.67 um.
- Image: surface 17, plane.

| position | a | b |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -6 | 6 |
| 3 | -12 | 12 |
| 4 | -18 | 18 |
| 5 | -24 | 24 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.5 | 1.681456 |  |
| 2 | even asphere | -5.2153 | 49.132686 | air |  |
| 3 | sphere | infinity | 0 | air | mirror face (the light goes straight on) |
| 4 | coordinate break |  | 18 |  | the light turns by twice the turn of the polygon |
| 5 | sphere | infinity | 5 | 1.794651 |  |
| 6 | even asphere | -15.21883 | 146.640659 | air |  |
| 7 | toroid | y: infinity, x: 37.257 | 3 | 1.513901 |  |
| 8 | sphere | infinity | 3 | air |  |
| 9 | sphere | infinity | 3 | 1.513901 |  |
| 10 | toroid | y: -89.17001, x: infinity | 121.359341 | air |  |
| 11 | sphere | infinity | 0 | air | second time on the mirror face (the light goes straight on) |
| 12 | coordinate break |  | 23.174939 |  | the light turns by twice the turn of the polygon |
| 13 | sphere | -72.17772 | 9 | 1.513901 |  |
| 14 | sphere | -53.03585 | 248.825061 | air |  |
| 15 | toroid | y: -1148.78167, x: 37.0477 | 4 | 1.488993 |  |
| 16 | toroid | y: -4146.00073, x: infinity | 100 | air |  |
| 17 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.964391 | -2.53025E-04 | -7.6801E-07 | 7.02682E-09 | 1.4514E-10 |
| 6 | -1.000017 | -1.52209E-05 | 0 | 0 | 0 |
| 16 | -146.925818 | -1.78144E-08 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | a | 0 | 0 | decenter first |
| 12 | 0 | 0 | b | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the last surface to the drum, taken as the place where the light is sharp along the scan line | position 1 | 100 | mm | 1.35 | printed | Table 1, in text.md |
| mt | lateral magnification of the transfer lenses across the scan line, from the first mirror face to the second (size) | position 1 | 1.57 |  | 0.02 | printed | text.md, paragraph 16 |
| ms | lateral magnification of the scanning lenses across the scan line, from the second mirror face to the drum (size) | position 1 | 0.418 |  | 0.009 | printed | text.md, paragraph 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: at the faces of the polygon the light goes straight on, and a coordinate
  break turns the axes by twice the turn of the polygon (column a at the first time, column b at the
  second).
- The lenses between the two reflections image the first point on the polygon onto the second. The
  second reflection adds to the turn of the first one.
- The polygon turns by 12 degrees to each side (printed: 24 degrees for the whole scan), so the
  light turns by 24 degrees at each face.
- Check with a ray trace that includes all terms, from the middle to the end of the line: along the
  scan line the focus is 10.4 mm in front of the drum to 1.2 mm behind it, across it 18.6 mm in
  front of the drum to 0.7 mm behind it. The beam lands 164.9 mm from the middle at the end of the
  line. The face of the real polygon moves a little while it turns, which this table leaves out.
- Aperture: at the first mirror face (surface 3) the beam is 0.84 wide along the scan line and 0.13
  across it, as printed.
- Field: the polygon turns by 24 degrees from the start of the scan to its end (printed, 2ω).
- The table was read by an AI from the text of the patent and traced before it was taken.
