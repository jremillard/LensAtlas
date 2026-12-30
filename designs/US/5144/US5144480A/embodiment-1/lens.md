# Zoom viewfinder, angular magnification 0.44 to 1.25

- lens: US5144480A/embodiment-1
- source: US5144480A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.44 to 1.25 times as large as
without it. The patent's title is "Keplerian zoom finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.7 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d4 | d9 |
|---|---|---|---|---|
| 1 | 0.4456 | 27.6 | 23.7681 | 1 |
| 2 | 0.7506 | 9.5 | 9.713 | 9.319 |
| 3 | 1.2682 | 2.5 | 1.3346 | 23.4332 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.7854 | 1.5 | 1.53636 / 40.57 |  |
| 2 | 7.2794 | 3.5 | air | asphere |
| 3 | 10.0306 | 2.7 | 1.72825 / 28.34 |  |
| 4 | 12.8643 | d4 | air |  |
| 5 | 19.354 | 4.2 | 1.62374 / 47.1 |  |
| 6 | -10.5901 | 1 | 1.80518 / 25.35 |  |
| 7 | -27.4573 | 2.5 | air |  |
| 8 | -7.8003 | 2.8 | 1.49108 / 57.57 |  |
| 9 | -7.1325 | d9 | air | asphere |
| 10 | infinity | 1 | 1.52216 / 58.8 |  |
| 11 | infinity | 27.1647 | air |  |
| 12 | infinity | 1 | air |  |
| 13 | infinity | 3.8 | 1.49108 / 57.57 |  |
| 14 | -16.1 | 26 | air |  |
| 15 | 28.83 | 3.2 | 1.49108 / 57.57 | asphere |
| 16 | -500 | 2.4 | air |  |
| 17 | 40 | 2.2 | 1.49108 / 57.57 |  |
| 18 | -500 | 15 | air |  |
| 19 | 1 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.34 | 9.5397E-06 | 3.5718E-08 | -2.2217E-09 | -6.384E-11 |
| 9 | -0.5 | -5.4144E-07 | 1.7239E-07 | 1.92E-09 | -1.5859E-10 |
| 15 | -1.15 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.4456 |  | 0.0076 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.7506 |  | 0.013 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.2682 |  | 0.022 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.99 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.13 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
