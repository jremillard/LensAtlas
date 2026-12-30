# Zoom viewfinder, angular magnification 0.36 to 0.89

- lens: US5956178A/embodiment-4
- source: US5956178A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.36 to 0.89 times as large as
without it. The patent's title is "Keplerian variable magnification viewfinder". Prisms are listed
as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: 4 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.355 | 33.2 | 18.32615 | 1.00086 | 11.07766 |
| 2 | 0.562 | not given | 11.90344 | 1.03713 | 17.46409 |
| 3 | 0.888 | 13.35 | 6.44245 | 3.67788 | 20.28434 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.9199 | 1 | 1.58518 / 30.24 |  |
| 2 | 6.7935 | d2 | air | asphere |
| 3 | 8.4089 | 2.9 | 1.49108 / 57.57 | asphere |
| 4 | -11.4801 | d4 | air | asphere |
| 5 | 15.1064 | 1 | 1.58518 / 30.24 |  |
| 6 | 7.5339 | d6 | air | asphere |
| 7 | 13.8519 | 3 | 1.49108 / 57.57 | asphere |
| 8 | -23.8545 | 4.8232 | air |  |
| 9 | infinity | 1 | 1.52216 / 58.8 |  |
| 10 | infinity | 8.39 | air |  |
| 11 | infinity | 15.24 | 1.5711 / 33.59 |  |
| 12 | infinity | 1 | air |  |
| 13 | 20.3196 | 3 | 1.49108 / 57.57 | asphere |
| 14 | -20.3618 | 15 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3624 | -3.0035E-06 | 1.1601E-05 | -7.3901E-07 | 1.4585E-08 | 0 | 0 | 0 |
| 3 | -1.9362 | 3.0146E-05 | -1.8191E-05 | -1.3902E-07 | 4.8482E-08 | -6.5461E-09 | -8.7973E-10 | 8.8788E-11 |
| 4 | -0.6348 | -1.0603E-04 | -2.3947E-05 | 1.4123E-07 | -1.0914E-07 | 0 | 0 | 0 |
| 6 | 1.008 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | -3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -4.3287 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.355 |  | 0.0055 | printed | table of the zoom positions |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.562 |  | 0.0055 | printed | table of the zoom positions |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.888 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The head of the table prints the magnification as 0.355 ~ 1.888. The table of the zoom positions
  has 0.888, which fits.
- The table was read by a program and not by a person.
