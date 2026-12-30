# Zoom viewfinder, angular magnification 0.31 to 1.23

- lens: US5861986A/embodiment-2
- source: US5861986A
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5461
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.31 to 1.23 times as large as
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.7 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 0.31 | 33.29 | 1.6 | 12.8 | 0.3 |
| 2 | 0.62 | not given | 6.18 | 3.31 | 5.22 |
| 3 | 1.24 | 9.32 | 1.56 | 0.23 | 12.92 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.5 | 1 | 1.58752 / 30.24 |  |
| 2 | 7.19 | d2 | air |  |
| 3 | -34.01 | 1 | 1.58752 / 30.24 | asphere |
| 4 | 15.34 | d4 | air | asphere |
| 5 | 12.04 | 1.6 | 1.49329 / 57.64 |  |
| 6 | -10.84 | 0.3 | air |  |
| 7 | 5.18 | 1.5 | 1.49329 / 57.64 |  |
| 8 | 6.89 | d8 | air | asphere |
| 9 | 14.61 | 11.38 | 1.58752 / 30.24 | asphere |
| 10 | -15 | 2.5 | air |  |
| 11 | infinity | 14.86 | 1.58752 / 30.24 |  |
| 12 | infinity | 0.53 | air |  |
| 13 | 13.24 | 2.5 | 1.49329 / 57.64 |  |
| 14 | -12.5 | 13 | air | asphere |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 8 | 1.73E-04 | -4.14E-06 | 6.17E-09 |
| 4 | -4.83 | -2.54E-04 | -4.61E-07 | -6.37E-08 |
| 8 | 2.24 | 2.58E-04 | 5.86E-07 | 2.02E-08 |
| 9 | -41.31 | 2.69E-04 | 2.55E-06 | 7.54E-10 |
| 14 | -1.59 | 6E-05 | 6.09E-06 | -1.82E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.31 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.24 |  | 0.014 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.62 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.63 to -1.60 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.27 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
