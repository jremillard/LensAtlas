# Zoom viewfinder, angular magnification 0.63 to 0.95

- lens: US4757336A/example-1
- source: US4757336A
- example: Example 1, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.63 to 0.95 times as large as
without it. The patent's title is "View finder of variable magnification".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.63 | 24.1 | 24.44 | 1.66 |
| 2 | 0.95 | 16.3 | 12.97 | 12.87 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -358.83 | 2 | 1.49171 / 57.4 |  |
| 2 | 18.49 | d2 | air |  |
| 3 | 36.96 | 7.56 | 1.7725 / 49.6 |  |
| 4 | -46.59 | d4 | air |  |
| 5 | -59.43 | 1.49 | 1.49171 / 57.4 |  |
| 6 | 36.11 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.63 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.95 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.01 to 0.00 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Field: the head of the table prints 48.2 degrees at the magnification 0.63 and 32.6 degrees at
  0.95 as full angles; the order of the print is reversed.
- The table was read by a program and not by a person.
