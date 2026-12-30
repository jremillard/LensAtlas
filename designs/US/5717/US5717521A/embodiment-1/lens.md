# Zoom viewfinder, angular magnification 0.3 to 0.87

- lens: US5717521A/embodiment-1
- source: US5717521A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 35.6 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.3 to 0.87 times as large as without it. The patent's title is "Super wide-angle variable
magnification view finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 0.3 | 35.6 | 3.583 | 10.811 | 9.96 |
| 2 | 0.676 | 15.9 | 4.167 | 1.984 | 18.197 |
| 3 | 0.87 | 11.95 | 1.571 | 1.2 | 21.606 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.016 | 1 | 1.492 / 57.4 | element 1 |
| 2 | 12.397 | d2 | air | asphere |
| 3 | 9.047 | 1.29 | 1.492 / 57.4 | element 2, asphere |
| 4 | 5 | d4 | air | asphere |
| 5 | 8.554 | 3.31 | 1.492 / 57.4 | element 3, asphere |
| 6 | -6.402 | 0.78 | air |  |
| 7 | -25.383 | 1 | 1.84666 / 23.8 | element 4 |
| 8 | 25.383 | 1.72 | 1.48749 / 70.4 | element 5 |
| 9 | -24.496 | d9 | air |  |
| 10 | 10.576 | 3.4 | 1.492 / 57.4 | element 6, asphere |
| 11 | infinity | 2.13 | air |  |
| 12 | infinity | 26.4 | 1.5168 / 64.2 | element 7 |
| 13 | infinity | 2.24 | air |  |
| 14 | 30.292 | 4.47 | 1.67003 / 47.2 | element 8 |
| 15 | -8.184 | 1 | 1.74077 / 27.8 | element 9 |
| 16 | -24.237 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.050709 | -1.696768E-04 | -2.841211E-05 | 0 | 0 |
| 3 | -20.10966 | -2.033045E-03 | 1.555063E-04 | -3.492197E-05 | 1.38607E-06 |
| 4 | -11.04189 | 1.863622E-03 | -3.193484E-04 | -7.050969E-06 | 1.681307E-07 |
| 5 | -15.64095 | 6.996547E-04 | -3.104219E-05 | -2.890336E-06 | 1.358639E-07 |
| 10 | -216.5626 | 1.724542E-03 | 6.655328E-05 | -6.791355E-06 | 1.214678E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.3 |  | 0.006 | printed | Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.87 |  | 0.0174 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the glasses 1.56883 / 56.0 and 1.72825 / 28.2 for the eyepiece. With them the
  light leaves with -13.5 dioptres and the magnifications are 22 percent too small. US5917650A by
  the same maker has the same eyepiece (radii 30.292, -8.184, -24.237) with 1.67003 / 47.2 and
  1.74077 / 27.8; with these the light leaves parallel at all positions and the printed
  magnifications come out, so they are used.
- The last thickness of the table, 19 mm, is taken as the distance to the pupil of the eye.
- The light leaves with 0.1, 0.1, 0.1 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
