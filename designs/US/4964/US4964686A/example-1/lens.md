# Viewfinder, angular magnification 0.48

- lens: US4964686A/example-1
- source: US4964686A
- example: Example 1, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.48 times as large as without it. The
patent's title is "Finder optical device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.4 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.14 | 2 | 1.49171 / 57.4 |  |
| 2 | -9.63 | 9.43 | air |  |
| 3 | 7.79 | 4.28 | 1.49171 / 57.4 |  |
| 4 | infinity | 31.4 | air |  |
| 5 | 25.85 | 0.72 | 1.84666 / 23.9 |  |
| 6 | 7.24 | 2.43 | 1.7725 / 49.6 |  |
| 7 | -22.44 | 29 | air |  |
| 8 | 10.62 | 3.2 | 1.49171 / 57.4 |  |
| 9 | infinity | 24.86 | air |  |
| 10 | infinity | 1.5 | 1.49171 / 57.4 |  |
| 11 | -20 | 0.15 | air |  |
| 12 | 20 | 1.5 | 1.49171 / 57.4 |  |
| 13 | infinity |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ft | focal length of surfaces 1 to 4 |  | 11.35 | mm | 0.045 | printed | printed with the table |
| fr | focal length of surfaces 5 to 7 |  | 18 | mm | 0.072 | printed | printed with the table |
| ff | focal length of surfaces 8 to 9 |  | 21.61 | mm | 0.086 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.90 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.27 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
