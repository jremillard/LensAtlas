# Zoom viewfinder, angular magnification 0.33 to 1.09

- lens: US6052225A/example-1
- source: US6052225A
- example: Example 1, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.33 to 1.09 times as large as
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.331 | 32.1 | 12.73 | 5.49 | 0.5 |
| 2 | 0.886 | not given | 5.13 | 1.39 | 12.2 |
| 3 | 1.086 | 9.8 | 2.18 | 1.54 | 15.01 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49171 / 57.4 |  |
| 2 | infinity | 1.5 | air |  |
| 3 | -19.72 | 1 | 1.49171 / 57.4 | asphere |
| 4 | 13.86 | d4 | air |  |
| 5 | -5.6 | 1 | 1.80518 / 25.4 |  |
| 6 | -10.05 | d6 | air |  |
| 7 | 13.09 | 3.6 | 1.49171 / 57.4 | asphere |
| 8 | -6.73 | d8 | air | asphere |
| 9 | infinity | 13 | 1.57099 / 50.8 |  |
| 10 | infinity | 7.75 | air |  |
| 11 | 14.99 | 1.5 | 1.50137 / 56.4 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.55 | 1.523 / 58.6 |  |
| 14 | infinity | 0.55 | 1.523 / 58.6 |  |
| 15 | infinity | 15.75 | air |  |
| 16 | 16.81 | 3 | 1.49171 / 57.4 |  |
| 17 | -16.58 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.849E-04 | -1.229E-06 | 0 |
| 7 | 0 | -6.315E-04 | -2.528E-05 | 0 |
| 8 | 0 | 2.626E-04 | -1.108E-05 | -3.27E-07 |
| 17 | 0 | 1.2E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.331 |  | 0.0013 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.086 |  | 0.0043 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.886 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.48 to -1.32 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.17 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- Object: The distance of the object is not printed. 3000 mm is taken as in examples 4 and 6, where
  the light then leaves with the same convergence, -1.0 dioptres, at every position.
- The table was read by a program and not by a person.
