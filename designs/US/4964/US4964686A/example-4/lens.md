# Viewfinder, angular magnification 0.54

- lens: US4964686A/example-4
- source: US4964686A
- example: Example 4, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.54 times as large as without it. The
patent's title is "Finder optical device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.6 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.142 | 2 | 1.49171 / 57.4 |  |
| 2 | -9.632 | 9.43 | air |  |
| 3 | 7.799 | 4.28 | 1.49171 / 57.4 |  |
| 4 | infinity | 30.49 | air |  |
| 5 | 20.766 | 2.43 | 1.6968 / 55.5 |  |
| 6 | -7.369 | 0.15 | air |  |
| 7 | -6.828 | 0.72 | 1.58347 / 30.2 |  |
| 8 | -45.349 | 31.19 | air |  |
| 9 | 10.627 | 3.2 | 1.49171 / 57.4 |  |
| 10 | infinity | 24.86 | air |  |
| 11 | infinity | 1.5 | 1.49171 / 57.4 |  |
| 12 | -20 | 0.15 | air |  |
| 13 | 20 | 1.5 | 1.49171 / 57.4 |  |
| 14 | infinity |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fp | focal length of surfaces 5 to 6 |  | 8.09 | mm | 0.032 | printed | printed with the table |
| fn | focal length of surfaces 7 to 8 |  | -13.87 | mm | 0.055 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.97 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.49 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
