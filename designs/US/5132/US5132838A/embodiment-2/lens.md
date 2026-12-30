# Zoom viewfinder, angular magnification 0.45 to 0.83

- lens: US5132838A/embodiment-2
- source: US5132838A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.45 to 0.83 times as large as
without it. The patent's title is "Keplerian zoom finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d8 |
|---|---|---|---|---|
| 1 | 0.449 | 27.75 | 9.3593 | 0.4407 |
| 2 | 0.6097 | not given | 4.8994 | 3.7246 |
| 3 | 0.8281 | 15.1 | 1.6154 | 8.1846 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.897 | 1.1 | 1.53636 / 40.57 |  |
| 2 | 4.475 | 2.8 | air | asphere |
| 3 | 5.6358 | 1.7 | 1.49108 / 57.57 |  |
| 4 | 7.1059 | d4 | air |  |
| 5 | 10.977 | 2.4 | 1.49108 / 57.57 |  |
| 6 | -15.13 | 1.5 | air |  |
| 7 | -5.0303 | 1.8 | 1.49108 / 57.57 |  |
| 8 | -4.742 | d8 | air | asphere |
| 9 | infinity | 0.7 | 1.52216 / 58.8 |  |
| 10 | infinity | 18.5 | air |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 2.9 | 1.49108 / 57.57 |  |
| 13 | -12.102 | 20.99 | air |  |
| 14 | 20.064 | 4.8 | 1.49108 / 57.57 | asphere |
| 15 | -29.51 | 16 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.29 | 1.5261E-04 | 3.4705E-06 | 4.3596E-08 | -8.9915E-09 |
| 8 | -0.54 | 3.2964E-05 | 4.7455E-07 | -5.2798E-08 | -5.6198E-09 |
| 14 | -2.4 | 0 | 0 | -5E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.449 |  | 0.0018 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.6097 |  | 0.0024 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.8281 |  | 0.0033 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.7 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.70 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.17 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
