# Zoom viewfinder, angular magnification 0.34 to 0.61

- lens: US5381265A/embodiment-3
- source: US5381265A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.34 to 0.61 times as large as
without it. The patent's title is "Keplerian zoom finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.8 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d8 |
|---|---|---|---|---|
| 1 | 0.3365 | 27.75 | 9.2281 | 12.582 |
| 2 | 0.4543 | not given | 4.5364 | 16.0569 |
| 3 | 0.6134 | 15.4 | 1.0614 | 20.7486 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.182 | 1.2 | 1.5741 / 35.09 |  |
| 2 | 4.9335 | 1.7 | air | asphere |
| 3 | 5.9881 | 2 | 1.49108 / 57.57 |  |
| 4 | 12.897 | d4 | air |  |
| 5 | 7.856 | 2.5 | 1.49108 / 57.57 |  |
| 6 | -63.39 | 1.5 | air |  |
| 7 | -4.8011 | 2 | 1.49108 / 57.57 |  |
| 8 | -4.5998 | d8 | air | asphere |
| 9 | 17.2013 | 3.2 | 1.49108 / 57.57 |  |
| 10 | -17.2013 | 3.45 | air |  |
| 11 | infinity | 0.7 | 1.52216 / 58.8 |  |
| 12 | infinity | 24.4 | air |  |
| 13 | 19.03 | 2.4 | 1.49108 / 57.57 | asphere |
| 14 | -34.809 | 16 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 2 | -0.332 | 2.2084E-07 |
| 8 | -0.743 | 5.7063E-07 |
| 13 | -1.74 | -5E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.3365 |  | 0.0013 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.4543 |  | 0.0018 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.6134 |  | 0.0025 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.7 | 1/m | 0.09 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.78 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.12 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
