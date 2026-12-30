# Zoom telescope, angular magnification 5.92 to 11.85

- lens: US5311355A/example-1
- source: US5311355A
- example: Example 1, in text.md
- type: afocal telescope
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

An afocal system with variable magnification: the eye looks through it and sees the object 5.92 to
11.85 times as large as without it. The patent's title is "Afocal zooming optical system". Prisms
are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 36 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d7 | d9 | d14 |
|---|---|---|---|---|---|
| 1 | 5.992 | 3.5 | 23.27 | 7.03 | 12.28 |
| 2 | 8.918 | 2.56 | 14.41 | 21.13 | 7.04 |
| 3 | 11.896 | 2.08 | 10.3 | 31.71 | 0.57 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.811 | 4.79 | 1.51633 / 64.1 |  |
| 2 | -38.439 | 1.31 | 1.62004 / 36.3 |  |
| 3 | -117.465 | 23.76 | air |  |
| 4 | infinity | 33.26 | 1.56883 / 56.3 |  |
| 5 | infinity | 1.58 | air |  |
| 6 | infinity | 30.09 | 1.56883 / 56.3 |  |
| 7 | infinity | d7 | air |  |
| 8 | -70.48 | 1.31 | 1.51633 / 64.1 |  |
| 9 | 26.398 | d9 | air |  |
| 10 | -322.719 | 1.31 | 1.80518 / 25.4 |  |
| 11 | 11.419 | 5.82 | 1.713 / 53.8 |  |
| 12 | -23.749 | 0.17 | air |  |
| 13 | 55.56 | 3.72 | 1.51633 / 64.1 |  |
| 14 | -21.238 | d14 | air |  |
| 15 | 35.161 | 2.56 | 1.51633 / 64.1 |  |
| 16 | -54.737 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 5.992 |  | 0.081 | printed | table 2, f0 / fe |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 8.918 |  | 0.076 | printed | table 2, f0 / fe |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 11.896 |  | 0.051 | printed | table 2, f0 / fe |
| f0_1 | focal length of surfaces 1 to 9 | position 1 | 100 | mm | 0.2 | printed | table 2 |
| fe_1 | focal length of surfaces 10 to 16 | position 1 | 16.69 | mm | 0.03 | printed | table 2 |
| f0_2 | focal length of surfaces 1 to 9 | position 2 | 133.95 | mm | 0.2679 | printed | table 2 |
| fe_2 | focal length of surfaces 10 to 16 | position 2 | 15.02 | mm | 0.03 | printed | table 2 |
| f0_3 | focal length of surfaces 1 to 9 | position 3 | 158.93 | mm | 0.31786 | printed | table 2 |
| fe_3 | focal length of surfaces 10 to 16 | position 3 | 13.36 | mm | 0.03 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.05 to -1.01 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.71 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The angular magnification is f0 divided by fe, both printed in table 2.
- The table was read by a program and not by a person.
