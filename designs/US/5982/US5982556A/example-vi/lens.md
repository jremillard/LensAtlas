# Viewfinder, angular magnification 0.514

- lens: US5982556A/example-vi
- source: US5982556A
- example: Example VI, in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.514 times as large as without it. The
patent's title is "Optical system and lens element for view finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.5 mm for
  drawings.
- Half field: 29.83 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.492 / 57.5 |  |
| 2 | 8.312 | 14.88 | air | asphere |
| 3 | 25.095 | 2 | 1.492 / 57.5 | asphere |
| 4 | -45.9 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.42E-04 | -1.6608E-06 | 2.883E-08 | -7.9624E-10 |
| 3 | 0 | -4.2564E-06 | 1.027E-06 | -8.3235E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.514 |  | 0.0023 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.95 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The patent draws the light for a pupil of 4 mm diameter at the eye.
- The patent prints 16.58 for the space behind surface 2. That is the number of Example II and does
  not fit the printed total length of 17.88, which needs 14.88. With 14.88 the convergence is also
  the same as in the other examples.
- The table was read by a program and not by a person.
