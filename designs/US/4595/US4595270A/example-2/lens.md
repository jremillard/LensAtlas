# Viewfinder, angular magnification 0.74

- lens: US4595270A/example-2
- source: US4595270A
- example: Example 2, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.74 times as large as without it. The
patent's title is "Finder system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.2 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.49171 / 57.4 |  |
| 2 | infinity | 12.37 | air |  |
| 3 | 42.773 | 3 | 1.49171 / 57.4 |  |
| 4 | -185.19 | 1.99 | air |  |
| 5 | -70.804 | 1.5 | 1.49171 / 57.4 |  |
| 6 | 16.545 | 2 | air |  |
| 7 | 46.748 | 1.5 | 1.523 / 58.6 |  |
| 8 | 41 | 14 | air |  |
| 9 | infinity | 2.5 | 1.523 / 58.6 |  |
| 10 | -33.282 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.738 |  | 0.003 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.82 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
