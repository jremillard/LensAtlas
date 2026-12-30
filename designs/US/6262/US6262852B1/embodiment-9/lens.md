# Zoom viewfinder, angular magnification 0.4 to 1.09

- lens: US6262852B1/embodiment-9
- source: US6262852B1
- example: Embodiment 9, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.09 times as large as without
it. The patent's title is "Real image mode finder and camera using the same". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 14.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.4 | 25.3 | 7.959 | 1.5428 | 2.049 |
| 2 | not given | not given | 2.8012 | 3.3244 | 5.3779 |
| 3 | 1.09 | 8.7 | 0.7015 | 0.602 | 10.2192 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.4452 | 0.74 | 1.58423 / 30.49 |  |
| 2 | 7.8334 | d2 | air | asphere |
| 3 | 7.0315 | 1.2173 | 1.49241 / 57.66 | asphere |
| 4 | 22.3993 | d4 | air |  |
| 5 | 8.5553 | 1.8299 | 1.49241 / 57.66 |  |
| 6 | -11.4068 | d6 | air | asphere |
| 7 | -19.7049 | 14.4 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.6 | 26.3784 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.7598 | air |  |
| 12 | 13.1926 | 2.221 | 1.49241 / 57.66 | asphere |
| 13 | -34.3712 | 17.3 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.4548 | 1.2169E-03 | 8.1002E-05 | -2.2431E-06 | -1.4313E-06 |
| 3 | -0.5302 | -6.9973E-04 | 1.0601E-04 | -3.0963E-06 | -5.4082E-07 |
| 6 | -10.846 | -3.5472E-04 | 1.6332E-05 | 1.438E-06 | -8.9593E-08 |
| 7 | -0.8642 | -4.2209E-04 | -1.2824E-04 | 2.1151E-05 | -1.3443E-06 |
| 12 | 1.0124 | -2.0216E-04 | 3.0233E-06 | -1.5842E-07 | 2.7017E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0059 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.09 |  | 0.0047 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.52 to -0.50 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.18 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
