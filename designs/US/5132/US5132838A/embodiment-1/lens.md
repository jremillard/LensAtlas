# Zoom viewfinder, angular magnification 0.38 to 0.93

- lens: US5132838A/embodiment-1
- source: US5132838A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.38 to 0.93 times as large as
without it. The patent's title is "Keplerian zoom finder optical system". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.8 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d4 | d8 |
|---|---|---|---|---|
| 1 | 0.3773 | 32 | 14.6017 | 19.1186 |
| 2 | 0.5935 | not given | 6.178 | 24.5082 |
| 3 | 0.9276 | 12.9 | 0.8823 | 32.8375 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.9325 | 1.3 | 1.5644 / 33.08 |  |
| 2 | 5.5345 | 2.1 | air | asphere |
| 3 | 6.9037 | 2.3 | 1.49108 / 57.57 |  |
| 4 | 11.351 | d4 | air |  |
| 5 | 12.6894 | 2.6 | 1.49108 / 57.57 |  |
| 6 | -19.0105 | 1.6 | air |  |
| 7 | -5.2294 | 2.4 | 1.49108 / 57.57 |  |
| 8 | -5.0604 | d8 | air | asphere |
| 9 | 23 | 3.2 | 1.49108 / 57.57 |  |
| 10 | -23 | 0.6 | air |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 36.75 | 1.56882 / 56.05 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | 20.988 | 3.2 | 1.49108 / 57.57 | asphere |
| 15 | -30.012 | 15 | air |  |
| 16 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.24 | -1.7697E-05 | 4.5178E-06 | -1.859E-07 | 1.5569E-10 |
| 8 | -0.56 | -2.0298E-05 | -3.7076E-06 | -3.0807E-08 | 7.8467E-10 |
| 14 | -2.35 | 0 | 0 | -3E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.3773 |  | 0.0015 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.5935 |  | 0.0024 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.9276 |  | 0.0037 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
