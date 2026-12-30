# Viewfinder, angular magnification 0.54

- lens: US4964686A/example-4
- source: US4964686A
- example: Example 4, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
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

- Object at a distance of 3000 from surface 1.
- Stop: surface 15.
- Aperture: 3 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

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
| 14 | infinity | 16 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fp | focal length of surfaces 5 to 6 |  | 8.09 | mm | 0.032 | printed | printed with the table |
| fn | focal length of surfaces 7 to 8 |  | -13.87 | mm | 0.055 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.06 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.49 dioptres of that.
- Aperture: the table prints an exit pupil of 3 mm diameter at the eye and 0.17 as the largest
  tangent of the light leaving the finder, an apparent half field of 9.6 degrees.
- The plots of the aberrations are drawn for an object at 3 m, as the text says.
- The table was read by a program and not by a person.
