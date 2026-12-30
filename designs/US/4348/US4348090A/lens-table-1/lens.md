# Viewfinder, angular magnification 0.57

- lens: US4348090A/lens-table-1
- source: US4348090A
- example: lens table 1, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.57 times as large as without it. The
patent's title is "Inverted Galilean finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.7 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.713 / 54 |  |
| 2 | 25.12 | 4.4 | air |  |
| 3 | infinity | 1.5 | 1.5168 / 64.1 |  |
| 4 | 66.577 | 14.4 | air |  |
| 5 | 49.6 | 2.8 | 1.5168 / 64.1 |  |
| 6 | infinity | 0.5 | air |  |
| 7 | 49.6 | 5.4 | 1.5168 / 64.1 |  |
| 8 | infinity |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.551 |  | 0.017 | printed | head of the table |
| f2 | focal length of surfaces 3 to 4 |  | -128.825 | mm | 0.52 | printed | printed with the table |
| f3 | focal length of surfaces 5 to 6 |  | 95.975 | mm | 0.38 | printed | printed with the table |
| f4 | focal length of surfaces 5 to 6 |  | 95.975 | mm | 0.38 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.92 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
