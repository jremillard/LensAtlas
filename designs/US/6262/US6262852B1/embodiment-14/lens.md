# Zoom viewfinder, angular magnification 0.37 to 1.18

- lens: US6262852B1/embodiment-14
- source: US6262852B1
- example: Embodiment 14, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.37 to 1.18 times as large as
without it. The patent's title is "Real image mode finder and camera using the same". Prisms are
listed as plane blocks of glass, so the light path is unfolded.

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
| 1 | 0.37 | 25.6 | 7.1902 | 4.8168 | 0.3 |
| 2 | not given | not given | 2.38 | 5.1206 | 4.8069 |
| 3 | 1.18 | 8 | 0.3179 | 0.7996 | 11.1876 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.2481 | 0.5 | 1.58423 / 30.49 |  |
| 2 | 6.939 | d2 | air | asphere |
| 3 | 6.6411 | 1 | 1.49241 / 57.66 | asphere |
| 4 | -33.8435 | d4 | air |  |
| 5 | 10.1631 | 1.7925 | 1.49241 / 57.66 |  |
| 6 | -15.8201 | d6 | air | asphere |
| 7 | -20.9612 | 14.4 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.6 | 26.3921 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.7565 | air |  |
| 12 | 13.1424 | 2.221 | 1.49241 / 57.66 | asphere |
| 13 | -34.7528 | 17.3 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -6.4906 | 1.2153E-03 | -6.0777E-05 | 4.2101E-05 | -6.2087E-06 |
| 3 | -0.5772 | -1.0875E-03 | 7.7167E-05 | 2.8316E-05 | -4.7912E-06 |
| 6 | -10.8883 | 2.8711E-05 | 1.8333E-05 | -1.4429E-07 | -2.3236E-07 |
| 7 | -3.1754 | -2.6146E-04 | -1.1264E-04 | 2.9418E-05 | -2.4589E-06 |
| 12 | 1.3861 | -2.1455E-04 | 6.8469E-07 | 5.8748E-10 | -1.6135E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.37 |  | 0.0024 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.18 |  | 0.0047 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.49 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.28 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
