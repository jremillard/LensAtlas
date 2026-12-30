# Zoom viewfinder, angular magnification 0.32 to 1.05

- lens: US6052225A/example-3
- source: US6052225A
- example: Example 3, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.32 to 1.05 times as large as
without it. The patent's title is "Variable magnification viewfinder". Prisms are listed as plane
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.2 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.324 | 31.8 | 14.97 | 3 | 0.68 |
| 2 | 0.756 | not given | 6.86 | 1.11 | 10.68 |
| 3 | 1.053 | 10 | 2.36 | 1.15 | 15.13 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49171 / 57.4 |  |
| 2 | infinity | 2 | air |  |
| 3 | -20.28 | 1 | 1.49171 / 57.4 | asphere |
| 4 | 13.32 | d4 | air |  |
| 5 | -5.38 | 1 | 1.80518 / 25.4 |  |
| 6 | -14.75 | d6 | air |  |
| 7 | 9.5 | 2.94 | 1.49171 / 57.4 | asphere |
| 8 | -5.86 | d8 | air | asphere |
| 9 | infinity | 13 | 1.49171 / 57.4 |  |
| 10 | infinity | 6.5 | air |  |
| 11 | 16.06 | 1.5 | 1.49171 / 57.4 |  |
| 12 | infinity | 1 | air |  |
| 13 | infinity | 0.4 | 1.523 / 58.6 |  |
| 14 | infinity | 0.55 | 1.523 / 58.6 |  |
| 15 | infinity | 15.79 | air |  |
| 16 | 16.8 | 3 | 1.49171 / 57.4 |  |
| 17 | -16.6 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 3.634E-04 | -3.246E-06 |
| 7 | 0 | -8.634E-04 | -1.369E-05 |
| 8 | 0 | 6.426E-04 | -8.947E-06 |
| 17 | 0 | 1.505E-04 | -7.269E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.324 |  | 0.0013 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.053 |  | 0.0042 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.756 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.20 to -1.00 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.21 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- Object: The distance of the object is not printed. 3000 mm is taken as in examples 4 and 6, where
  the light then leaves with the same convergence, -1.0 dioptres, at every position.
- The table was read by a program and not by a person.
