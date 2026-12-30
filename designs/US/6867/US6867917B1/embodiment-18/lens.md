# Zoom viewfinder, angular magnification 0.39 to 1.04

- lens: US6867917B1/embodiment-18
- source: US6867917B1
- example: Embodiment 18, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.39 to 1.04 times as large as
without it. The patent's title is "Real-image finder optical system". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.1 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.38 | 13.7 | 7.33 |
| 2 | 1.03 | 4.04 | 16.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.011 | 1.3 | 1.58547 / 29.9 | asphere |
| 2 | 9.507 | d2 | air | asphere |
| 3 | 8.057 | 2.2 | 1.49176 / 57.4 | asphere |
| 4 | -9.691 | d4 | air |  |
| 5 | -28.097 | 1.7 | 1.49176 / 57.4 | asphere |
| 6 | 8.897 | 8.34 | air |  |
| 7 | 23.172 | 3 | 1.49176 / 57.4 |  |
| 8 | -11.23 | 9.92 | air |  |
| 9 | infinity | 12.5 | 1.49176 / 57.4 |  |
| 10 | infinity | 1.1 | air |  |
| 11 | 80.802 | 9.9 | 1.49176 / 57.4 |  |
| 12 | infinity | 1.5 | air |  |
| 13 | 15.289 | 2.5 | 1.49176 / 57.4 | asphere |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.38E-04 | -1.76E-05 |
| 2 | 0 | 5.97E-04 | -8.45E-06 |
| 3 | 0 | -7.09E-04 | 3.8E-07 |
| 5 | 0 | -1.064E-03 | -1.31E-06 |
| 13 | 0 | -7.67E-05 | -3.13E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.38 |  | 0.0059 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.03 |  | 0.01 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1.03 | 1/m | 0.08 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 to -0.96 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.04 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with the printed dioptres at every position.
- The printed magnification is fo/fe, the ratio of the focal lengths. Seen from the eye it is 1 to 3
  percent smaller, because the eyepiece is set to about -1 dioptre.
- The table was read by a program and not by a person.
