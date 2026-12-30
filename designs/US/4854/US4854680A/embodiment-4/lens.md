# Zoom viewfinder, angular magnification 0.45 to 0.89

- lens: US4854680A/embodiment-4
- source: US4854680A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.45 to 0.89 times as large as
without it. The patent's title is "Zoom view finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.7 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d4 | d7 | d9 |
|---|---|---|---|---|
| 1 | 0.45 | 23.108 | 0.5 | 0.8 |
| 2 | 0.636 | 14.095 | 3.309 | 7.344 |
| 3 | 0.9 | 8.313 | 0.5 | 16.015 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 494.598 | 1 | 1.804 / 46.57 |  |
| 2 | 38.387 | 3.752 | air |  |
| 3 | -53.422 | 1 | 1.55963 / 61.17 |  |
| 4 | 33.062 | d4 | air |  |
| 5 | 100.077 | 2.397 | 1.80518 / 25.43 |  |
| 6 | 30.804 | 7.088 | 1.72916 / 54.68 |  |
| 7 | -49.534 | d7 | air |  |
| 8 | 36.01 | 4.301 | 1.883 / 40.78 |  |
| 9 | -196.828 | d9 | air |  |
| 10 | -95.438 | 1 | 1.58913 / 60.97 |  |
| 11 | 23.21 | 10.9 | air |  |
| 12 | infinity | 0.8 | 1.50137 / 56.4 |  |
| 13 | infinity | 14.1 | air |  |
| 14 | -20.4108 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.45 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.636 |  | 0.005 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.9 |  | 0.055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
