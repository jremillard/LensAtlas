# Zoom viewfinder, angular magnification 0.33 to 1.1

- lens: US6052225A/example-2
- source: US6052225A
- example: Example 2, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.33 to 1.1 times as large as without
it. The patent's title is "Variable magnification viewfinder". Prisms are listed as plane blocks of
glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.33 | 31.8 | 10.81 | 7.81 | 0.5 |
| 2 | 0.625 | not given | 9.05 | 2.57 | 7.5 |
| 3 | 1.104 | 9.9 | 2.21 | 1.64 | 15.28 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49171 / 57.4 |  |
| 2 | infinity | 1.5 | air |  |
| 3 | -42.83 | 1 | 1.49171 / 57.4 | asphere |
| 4 | 11.96 | d4 | air |  |
| 5 | -5.76 | 1 | 1.80518 / 25.4 |  |
| 6 | -10.16 | d6 | air |  |
| 7 | 17.83 | 3.68 | 1.49171 / 57.4 | asphere |
| 8 | -6.47 | d8 | air | asphere |
| 9 | infinity | 12.6 | 1.57099 / 50.8 |  |
| 10 | infinity | 7.75 | air |  |
| 11 | 14.99 | 1.5 | 1.50137 / 56.4 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.55 | 1.523 / 58.6 |  |
| 14 | infinity | 0.55 | 1.523 / 58.6 |  |
| 15 | infinity | 16.09 | air |  |
| 16 | 16.81 | 3 | 1.49171 / 57.4 |  |
| 17 | -16.58 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.394E-04 | -5.816E-07 | 0 |
| 7 | 0 | -7.112E-04 | -5.413E-05 | 0 |
| 8 | 0 | 1.571E-04 | -2.701E-05 | -1.441E-07 |
| 17 | 0 | 1.502E-04 | -7.055E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.33 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.104 |  | 0.0044 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.625 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.34 to -0.11 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- Object: The distance of the object is not printed. 3000 mm is taken as in examples 4 and 6, where
  the light then leaves with the same convergence, -1.0 dioptres, at every position.
- The table was read by a program and not by a person.
