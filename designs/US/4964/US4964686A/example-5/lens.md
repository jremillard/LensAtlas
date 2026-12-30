# Viewfinder, angular magnification 0.55

- lens: US4964686A/example-5
- source: US4964686A
- example: Example 5, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.55 times as large as without it. The
patent's title is "Finder optical device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.6 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5032 | 2.6 | 1.49171 / 57.4 |  |
| 2 | -8.086 | 9.05 | air |  |
| 3 | 8.086 | 2.6 | 1.49171 / 57.4 |  |
| 4 | -5032 | 29.78 | air |  |
| 5 | 10.078 | 0.8 | 1.84666 / 23.9 |  |
| 6 | 6.343 | 0.15 | air |  |
| 7 | 6.986 | 2.45 | 1.49171 / 57.4 |  |
| 8 | -11.8 | 25.07 | air |  |
| 9 | 11.091 | 2.4 | 1.49171 / 57.4 |  |
| 10 | -5032 | 23.13 | air |  |
| 11 | 144.93 | 1.8 | 1.49171 / 57.4 |  |
| 12 | -20.709 | 0.15 | air |  |
| 13 | 20.709 | 1.8 | 1.49171 / 57.4 |  |
| 14 | -144.93 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fp | focal length of surfaces 7 to 8 |  | 9.33 | mm | 0.037 | printed | printed with the table |
| fn | focal length of surfaces 5 to 6 |  | -22.41 | mm | 0.09 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.97 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.02 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Aperture: the table prints an exit pupil of 3 mm diameter at the eye and 0.17 as the largest
  tangent of the light leaving the finder, an apparent half field of 9.6 degrees.
- The plots of the aberrations are drawn for an object at 3 m, as the text says.
- The table was read by a program and not by a person.
