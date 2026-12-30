# Zoom viewfinder, angular magnification 0.45 to 0.63

- lens: US4854680A/embodiment-1
- source: US4854680A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.45 to 0.63 times as large as
without it. The patent's title is "Zoom view finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.9 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 0.45 | 21.1 | 0.49 | 0.5 |
| 2 | 0.535 | 17.44 | 1.11 | 3.54 |
| 3 | 0.636 | 14.51 | 0.54 | 7.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.787 | 1 | 1.7725 / 49.66 |  |
| 2 | 20.512 | d2 | air |  |
| 3 | infinity | 3.7 | 1.50137 / 56.4 |  |
| 4 | -24.001 | d4 | air |  |
| 5 | 27.047 | 3.97 | 1.72916 / 54.68 |  |
| 6 | -119.184 | d6 | air |  |
| 7 | -146.355 | 1 | 1.5927 / 35.29 |  |
| 8 | 20.997 | 10.44 | air |  |
| 9 | infinity | 0.8 | 1.50137 / 56.4 |  |
| 10 | infinity | 15 | air |  |
| 11 | -17.0827 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.45 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.535 |  | 0.0047 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.636 |  | 0.0057 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
