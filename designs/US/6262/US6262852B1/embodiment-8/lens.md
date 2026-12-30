# Zoom viewfinder, angular magnification 0.4 to 1.04

- lens: US6262852B1/embodiment-8
- source: US6262852B1
- example: Embodiment 8, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.4 to 1.04 times as large as without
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
| 1 | 0.4 | 24.9 | 7.4701 | 2.5108 | 1.8184 |
| 2 | not given | not given | 3.4835 | 3.1293 | 4.9596 |
| 3 | 1.04 | 9.1 | 1.0312 | 0.7 | 9.9844 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.6636 | 0.7 | 1.58423 / 30.49 |  |
| 2 | 7.0952 | d2 | air | asphere |
| 3 | 5.502 | 1.6315 | 1.49241 / 57.66 | asphere |
| 4 | -132.8127 | d4 | air |  |
| 5 | 14.2653 | 1.3867 | 1.49241 / 57.66 |  |
| 6 | -14.9657 | d6 | air | asphere |
| 7 | -16.369 | 13.0005 | 1.52542 / 55.78 | asphere |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 10.7238 | 26.9129 | 1.52542 / 55.78 |  |
| 11 | infinity | 1.5972 | air |  |
| 12 | 11.2912 | 2.4593 | 1.49241 / 57.66 | asphere |
| 13 | -63.5641 | 16.9 | air |  |
| 14 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -12.1237 | 3.5268E-03 | -3.1387E-04 | 3.878E-05 | -4.5175E-06 |
| 3 | -0.2993 | -9.1956E-04 | 6.6052E-05 | -2.5063E-06 | -6.4242E-07 |
| 6 | -9.1896 | 6.2847E-05 | 6.678E-05 | -5.3031E-06 | 4.6131E-08 |
| 7 | 17.5731 | -3.1963E-05 | -8.3475E-05 | 1.4901E-05 | -7.6044E-07 |
| 12 | 2.4192 | -3.8284E-04 | 6.5181E-07 | -2.098E-07 | -1.7447E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.4 |  | 0.0037 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.04 |  | 0.0068 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.08 dioptres of that.
- Object: the patent does not print the distance. 3000 mm is taken because the light then leaves at
  every position of nearly all finders of this patent with a convergence of about -0.5 dioptres.
- The table was read by a program and not by a person.
