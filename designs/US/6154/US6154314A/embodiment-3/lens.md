# Zoom viewfinder, angular magnification 0.52 to 1.2

- lens: US6154314A/embodiment-3
- source: US6154314A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.52 to 1.2 times as large as without
it. The patent's title is "Real image mode variable magnification finder". Prisms are listed as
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
| 1 | 0.52 | 25.9 | 7.0859 | 2.7979 | 1.3663 |
| 2 | 0.74 | 17.2 | 3.6866 | 2.2037 | 4.6677 |
| 3 | 1.2 | 10.4 | 0.7553 | 0.4436 | 11.2316 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.9667 | 0.7628 | 1.58423 / 30.49 |  |
| 2 | 11.5854 | d2 | air | asphere |
| 3 | 6.4361 | 2.1146 | 1.49241 / 57.66 | asphere |
| 4 | -19.1554 | d4 | air |  |
| 5 | 52.5849 | 1.3055 | 1.49241 / 57.66 |  |
| 6 | -24.0143 | d6 | air | asphere |
| 7 | -1713.5413 | 13 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 11.1869 | 23.9013 | 1.52542 / 55.78 |  |
| 11 | -38.864 | 0.5 | air |  |
| 12 | 16.3063 | 2.3477 | 1.52542 / 55.78 | asphere |
| 13 | -33.028 | 16.9401 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -13.7398 | 4.0147E-04 | -2.3336E-06 | -4.9421E-07 | 2.0929E-08 |
| 3 | 1.1401 | -1.4209E-03 | 1.1084E-05 | -1.1398E-06 | -8.3722E-08 |
| 6 | -5.8988 | 5.2171E-04 | -1.0596E-06 | 3.1513E-06 | -1.8097E-07 |
| 7 | 21.513 | -3.8863E-04 | 7.0908E-05 | -6.418E-06 | 1.7185E-07 |
| 12 | 0.9802 | -1.6072E-04 | 1.4601E-06 | -1.2801E-08 | -1.748E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.52 |  | 0.0089 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.74 |  | 0.003 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.2 |  | 0.0048 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 to -0.49 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.30 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
