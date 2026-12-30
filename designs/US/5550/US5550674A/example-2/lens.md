# Zoom viewfinder, angular magnification 0.34 to 0.6

- lens: US5550674A/example-2
- source: US5550674A
- example: Example 2, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.34 to 0.6 times as large as without
it. The patent's title is "Real time type viewfinder". Prisms are listed as plane blocks of glass,
so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.8 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d6 |
|---|---|---|---|
| 1 | 0.34 | 15.46 | 11.18 |
| 2 | 0.6 | 8.39 | 18.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -84.257 | 1.5 | 1.49176 / 57.4 | asphere |
| 2 | 6.297 | d2 | air | asphere |
| 3 | 9.166 | 2.8 | 1.49176 / 57.4 | asphere |
| 4 | -8.336 | 0.2 | air |  |
| 5 | -8.043 | 1.5 | 1.58547 / 29.9 |  |
| 6 | -12.67 | d6 | air | asphere |
| 7 | 10.148 | 2.5 | 1.49176 / 57.4 | asphere |
| 8 | 15.767 | 3.05 | air | asphere |
| 9 | 13.165 | 2.5 | 1.49176 / 57.4 |  |
| 10 | infinity | 4 | air |  |
| 11 | infinity | 21.7 | 1.49176 / 57.4 |  |
| 12 | infinity | 1.2 | air |  |
| 13 | 15.326 | 2.6 | 1.49176 / 57.4 | asphere |
| 14 | -14.868 | 1.2 | air |  |
| 15 | -30 | 1.2 | 1.49176 / 57.4 |  |
| 16 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.5863E-04 | 1.1551E-05 | -7.0129E-08 |
| 2 | 0 | -1.2792E-03 | 1.2798E-05 | 0 |
| 3 | 0 | -1.8842E-04 | 4.5735E-06 | 0 |
| 6 | 0 | 1.6119E-04 | 3.9369E-06 | 0 |
| 7 | 0 | -9.9484E-04 | -6.6867E-05 | 0 |
| 8 | 0 | -1.1271E-03 | -8.5236E-05 | 1.7296E-06 |
| 13 | 0 | -1.5848E-04 | 3.1926E-07 | -3.6849E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.34 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.6 |  | 0.055 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.13 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.11 to -0.89 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
