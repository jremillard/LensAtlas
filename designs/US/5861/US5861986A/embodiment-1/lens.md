# Zoom viewfinder, angular magnification 0.31 to 1.08

- lens: US5861986A/embodiment-1
- source: US5861986A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5461
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.31 to 1.08 times as large as
without it. The patent's title is "Zoom finder optical system". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), as the patent says, and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.2 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 0.31 | 33.29 | 2.4 | 13 | 0.8 |
| 2 | 0.58 | not given | 7.12 | 3.96 | 5.12 |
| 3 | 1.0794 | 10.68 | 4.02 | 0.33 | 11.85 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.5 | 1 | 1.58752 / 30.24 |  |
| 2 | 7.78 | d2 | air |  |
| 3 | -61.51 | 1 | 1.58752 / 30.24 | asphere |
| 4 | 11.23 | d4 | air |  |
| 5 | 16.75 | 2.8 | 1.49329 / 57.64 |  |
| 6 | -9.72 | 0.5 | air |  |
| 7 | 5.97 | 1.9 | 1.49329 / 57.64 |  |
| 8 | 9.55 | d8 | air | asphere |
| 9 | 15 | 11.13 | 1.58752 / 30.24 | asphere |
| 10 | -15 | 2.5 | air |  |
| 11 | infinity | 14.86 | 1.58752 / 30.24 |  |
| 12 | infinity | 0.53 | air |  |
| 13 | 13.24 | 2.5 | 1.49329 / 57.64 |  |
| 14 | -12.5 | 13 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 8.13 | 3.39E-04 | -4.65E-06 | 7.01E-09 |
| 8 | 1.41 | 2.67E-04 | 6.19E-07 | 2.05E-08 |
| 9 | -41.83 | 1.37E-04 | -7.6E-08 | -9.92E-07 |
| 14 | -2.76 | 3.2E-05 | 3.24E-06 | -3.28E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.31 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.0794 |  | 0.0043 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.58 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.03 to -1.01 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.07 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table of the aspheric surfaces ends with A10 = -5.00 x 10^-10 and does not show if it belongs
  to surface 9 or 14. It is left out; it changes the rays very little.
- The table was read by a program and not by a person.
