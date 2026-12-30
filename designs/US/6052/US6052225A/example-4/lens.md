# Zoom viewfinder, angular magnification 0.32 to 1.05

- lens: US6052225A/example-4
- source: US6052225A
- example: Example 4, in text.md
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.1 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.323 | 31.8 | 16.13 | 3.15 | 0.5 |
| 2 | 0.715 | not given | 8.61 | 0.67 | 10.5 |
| 3 | 1.049 | 10 | 2.62 | 1.06 | 16.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.49171 / 57.4 |  |
| 2 | infinity | 2 | air |  |
| 3 | -14.66 | 1 | 1.49171 / 57.4 | asphere |
| 4 | 19.34 | d4 | air |  |
| 5 | -6.26 | 1 | 1.80518 / 25.4 |  |
| 6 | -11.73 | d6 | air |  |
| 7 | 12.18 | 1.88 | 1.49171 / 57.4 | asphere |
| 8 | -6.91 | d8 | air | asphere |
| 9 | infinity | 13.6 | 1.49171 / 57.4 |  |
| 10 | -17.74 | 7.8 | air |  |
| 11 | infinity | 0.4 | 1.523 / 58.6 |  |
| 12 | infinity | 0.4 | 1.523 / 58.6 |  |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 12.4 | 1.5709 / 33.8 |  |
| 15 | infinity | 6 | air |  |
| 16 | 16.8 | 3 | 1.49171 / 57.4 |  |
| 17 | -16.6 |  | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 4.828E-04 | -4.046E-06 |
| 7 | 0 | -5.205E-04 | 9.352E-07 |
| 8 | 0 | 3.595E-04 | -5.05E-08 |
| 17 | 0 | 1.424E-04 | -6.861E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.323 |  | 0.0013 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.049 |  | 0.0042 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.715 |  | 0.0055 | printed | table of the zoom positions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.05 to -1.00 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.20 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The table was read by a program and not by a person.
