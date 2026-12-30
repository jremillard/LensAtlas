# Zoom viewfinder, angular magnification 0.45 to 0.79

- lens: US4854680A/embodiment-3
- source: US4854680A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.45 to 0.79 times as large as
without it. The patent's title is "Zoom view finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.4 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 0.45 | 21.349 | 0.71 | 0.899 |
| 2 | 0.595 | 15.778 | 2.709 | 4.472 |
| 3 | 0.788 | 11.251 | 1.916 | 9.792 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 942.099 | 1 | 1.58144 / 40.75 |  |
| 2 | 17.407 | 1.938 | air |  |
| 3 | -153.024 | 1 | 1.58144 / 40.75 |  |
| 4 | 24.249 | d4 | air |  |
| 5 | 54.974 | 3.707 | 1.72916 / 54.68 |  |
| 6 | -30.7 | d6 | air |  |
| 7 | 24.84 | 2.752 | 1.72916 / 54.68 |  |
| 8 | 131.787 | d8 | air |  |
| 9 | -52.27 | 1 | 1.59551 / 39.21 |  |
| 10 | 20.389 | 10 | air |  |
| 11 | infinity | 0.8 | 1.50137 / 56.4 |  |
| 12 | infinity |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.45 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.595 |  | 0.0024 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.788 |  | 0.0032 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
