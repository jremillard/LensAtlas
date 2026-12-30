# Zoom viewfinder, angular magnification 0.37 to 0.76

- lens: US5815312A/example-5
- source: US5815312A
- example: Example 5, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.37 to 0.76 times as large as
without it. The patent's title is "Real image type finder". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.3 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 0.37 | 6.11 | 0.77 | 2.37 |
| 2 | not given | 4.58 | 3.96 | 0.7 |
| 3 | 0.76 | 1.33 | 7.16 | 0.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.874 | 1 | 1.58423 / 30.49 | asphere |
| 2 | -185.034 | d2 | air |  |
| 3 | 15.217 | 5.04 | 1.49241 / 57.66 | asphere |
| 4 | -6.5257 | d4 | air |  |
| 5 | -5.618 | 1 | 1.49241 / 57.66 | asphere |
| 6 | 8.275 | d6 | air |  |
| 7 | 6.758 | 1.93 | 1.49241 / 57.66 |  |
| 8 | -7.23 | 14 | air | asphere |
| 9 | 9.044 | 29.5 | 1.52542 / 55.78 |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 12.2 | 2.1 | 1.49241 / 57.66 |  |
| 12 | -69.944 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.1241E-03 | -2.8423E-05 | 1.4734E-06 | -3.4773E-08 |
| 3 | 0 | -1.7877E-03 | -2.5309E-06 | -6.6392E-06 | 0 |
| 5 | 0 | 1.8495E-03 | -1.832E-04 | 8.7773E-05 | 0 |
| 8 | 0 | 1.0147E-03 | 2.9369E-04 | -3.3838E-05 | 0 |
| 12 | 0 | 1.2938E-04 | -1.4813E-06 | 4.1663E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.37 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.76 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.45 to -0.31 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.18 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The patent prints 1 + K for the conic constant, or the letter for it means that: rays only come
  together this way. 1 is subtracted here.
- The table was read by a program and not by a person.
