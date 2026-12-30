# Laser scanning optics with two reflections at one polygon, Table 7

- lens: US6445483B1/table-7
- source: US6445483B1
- example: Tables 7 and 8, in text.md
- type: laser scanning lens
- elements: 11
- surfaces: sphere, even asphere, toroid or cylinder, tilted and decentered
- materials: refractive index
- configurations: 5
- object: finite
- half_field_deg: 18
- wavelength_um: 0.78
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
- Refractive index is at 780 nm, the wavelength of the laser.

## System

- Object: 1 in front of surface 1.
- Stop: surface 19.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.25
  at the object for drawings.
- Field: not given. The scan comes from the turning of the polygon, see the positions.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 27, plane.

| position | a | b |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -4.5 | 4.5 |
| 3 | -9 | 9 |
| 4 | -13.5 | 13.5 |
| 5 | -18 | 18 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.25 | 1.510723 |  |
| 2 | sphere | infinity | 2.09049 | air |  |
| 3 | sphere | infinity | 2 | 1.675004 |  |
| 4 | even asphere | -3.00377 | 2 | air |  |
| 5 | toroid | y: infinity, x: 78.04541 | 3 | 1.510723 |  |
| 6 | sphere | infinity | 135 | air |  |
| 7 | sphere | infinity | 0 | air | mirror face (the light goes straight on) |
| 8 | coordinate break |  | 16.175753 |  | the light turns by twice the turn of the polygon |
| 9 | sphere | infinity | 6.5 | 1.785649 |  |
| 10 | toroid | y: -18.4367, x: infinity | 1 | air |  |
| 11 | toroid | y: 24.49575, x: infinity | 5.5 | 1.785649 |  |
| 12 | sphere | infinity | 2.5 | air |  |
| 13 | toroid | y: -21.73972, x: infinity | 3 | 1.510723 |  |
| 14 | sphere | infinity | 85.324247 | air |  |
| 15 | toroid | y: infinity, x: 52.80282 | 3 | 1.510723 |  |
| 16 | sphere | infinity | 54 | air |  |
| 17 | sphere | infinity | 3 | 1.510723 |  |
| 18 | sphere | -69.63164 | 120 | air |  |
| 19 | sphere | infinity | 0 | air | second time on the mirror face (the light goes straight on) |
| 20 | coordinate break |  | 24.425089 |  | the light turns by twice the turn of the polygon |
| 21 | sphere | -84.40839 | 9 | 1.510723 |  |
| 22 | sphere | -59.40511 | 2 | air |  |
| 23 | sphere | infinity | 4 | 1.510723 |  |
| 24 | sphere | infinity | 256.574911 | air |  |
| 25 | toroid | y: -1475.39378, x: 37.95675 | 4.005042 | 1.486244 |  |
| 26 | toroid | y: -18216.95051, x: infinity | 100.27909 | air |  |
| 27 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.736381 | -8.06641E-04 | -6.02027E-06 | 1.02118E-06 |
| 26 | 0 | 1.74295E-08 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | a | 0 | 0 | decenter first |
| 20 | 0 | 0 | b | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t | distance from the last surface to the drum, taken as the place where the light is sharp along the scan line | position 1 | 100.27909 | mm | 3.02 | printed | Table 7, in text.md |
| mt | lateral magnification of the transfer lenses across the scan line, from the first mirror face to the second (size) | position 1 | 1.12 |  | 0.02 | printed | text.md, paragraph 113 |
| mty | ratio of the beam widths behind and in front of the transfer lenses, along the scan line (size) | position 1 | 8.24 |  | 0.04 | printed | text.md, paragraph 113 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: at the faces of the polygon the light goes straight on, and a coordinate
  break turns the axes by twice the turn of the polygon (column a at the first time, column b at the
  second).
- The lenses between the two reflections image the first point on the polygon onto the second. The
  second reflection adds to the turn of the first one.
- The polygon turns by up to 9 degrees to each side here. This is a choice; the light then lands 135
  mm from the middle.
- Check with a ray trace that includes all terms, from the middle to the end of the line: along the
  scan line the focus is 2.6 to 16.0 mm behind the drum, across it 5.9 mm in front of the drum to
  7.7 mm behind it. The beam lands 134.6 mm from the middle at the end of the line. The face of the
  real polygon moves a little while it turns, which this table leaves out.
- The text tilts three faces across the scan line, which this table leaves out: surface 24 by 13
  degrees (it is a prism that straightens the scan line), surface 25 by 8.750387 degrees and surface
  26 by 2.875374 degrees. The sides are only in the figures. The printed magnification of the
  scanning lenses across the line is 0.406; without the tilts it is 0.387.
- Aperture: a rectangular stop at surface 3, 0.7154 wide along the scan line and 1.0526 across it,
  as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
