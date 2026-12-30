# Zoom viewfinder, angular magnification 0.31 to 0.99

- lens: US6052225A/example-6
- source: US6052225A
- example: Example 6, in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.31 to 0.99 times as large as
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d4 | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 0.307 | 31.8 | 8.91 | 7.28 | 0.51 |
| 2 | 0.405 | not given | 10.05 | 3.65 | 3.01 |
| 3 | 0.986 | 9.8 | 2.39 | 0.88 | 13.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49171 / 57.4 |  |
| 2 | infinity | 1.5 | air |  |
| 3 | -29.65 | 1 | 1.49171 / 57.4 | asphere |
| 4 | 10.82 | d4 | air |  |
| 5 | -8.76 | 1 | 1.49171 / 57.4 |  |
| 6 | -29.79 | d6 | air |  |
| 7 | 16.07 | 1.8 | 1.49171 / 57.4 | asphere |
| 8 | -201.07 | 0.2 | air |  |
| 9 | 43.26 | 1.8 | 1.49171 / 57.4 |  |
| 10 | -7.46 | d10 | air | asphere |
| 11 | infinity | 18.8 | 1.49171 / 57.4 |  |
| 12 | infinity | 0.25 | air |  |
| 13 | 10.09 | 2.5 | 1.49171 / 57.4 |  |
| 14 | infinity | 0.25 | air |  |
| 15 | infinity | 0.15 | 1.49171 / 57.4 |  |
| 16 | infinity | 0.4 | 1.523 / 58.6 |  |
| 17 | infinity | 0.4 | 1.523 / 58.6 |  |
| 18 | infinity | 0.15 | 1.49171 / 57.4 |  |
| 19 | infinity | 16.12 | air |  |
| 20 | 12.8 | 3 | 1.49171 / 57.4 | asphere |
| 21 | -24.22 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.802E-04 | -2.223E-06 |
| 7 | 0 | -1.02E-03 | -3.874E-05 |
| 10 | 0 | -1.127E-04 | -1.991E-05 |
| 20 | 0 | -1.4E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.307 |  | 0.0012 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.986 |  | 0.0039 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.405 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.99 to -0.98 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.09 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by a program and not by a person.
