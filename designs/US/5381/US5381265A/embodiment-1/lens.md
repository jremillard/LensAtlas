# Zoom viewfinder, angular magnification 0.38 to 0.69

- lens: US5381265A/embodiment-1
- source: US5381265A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.38 to 0.69 times as large as
without it. The patent's title is "Keplerian zoom finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.1 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.3827 | 27.1 | 8.879 | 7.795 |
| 2 | 0.5144 | not given | 4.268 | 11.231 |
| 3 | 0.693 | 14 | 0.818 | 15.886 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.348 | 1.1 | 1.5741 / 35.09 | asphere |
| 2 | 45.386 | d2 | air |  |
| 3 | 13.736 | 3.2 | 1.49108 / 57.57 |  |
| 4 | -11.663 | d4 | air | asphere |
| 5 | 285.644 | 3.6 | 1.49108 / 57.57 |  |
| 6 | -8.528 | 7.02 | air | asphere |
| 7 | infinity | 0.7 | 1.52216 / 58.8 |  |
| 8 | infinity | 22 | air |  |
| 9 | 18.5 | 3 | 1.49108 / 57.57 | asphere |
| 10 | -29.506 | 15 | air |  |
| 11 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.5 | 0 | 0 | 2.6134E-07 | 0 |
| 4 | -8.12 | -2.277E-04 | 4.2695E-06 | 1.4023E-07 | -2.6744E-09 |
| 6 | -2.23 | 0 | 0 | -9.9216E-10 | 0 |
| 9 | -1.97 | 0 | 0 | -1E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.3827 |  | 0.0015 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.5144 |  | 0.0021 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.693 |  | 0.0028 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -0.7 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.70 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.09 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
