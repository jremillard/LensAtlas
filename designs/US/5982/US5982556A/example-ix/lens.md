# Viewfinder, angular magnification 0.54

- lens: US5982556A/example-ix
- source: US5982556A
- example: Example IX, in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.54 times as large as without it. The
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.6 mm for
  drawings.
- Half field: 29.83 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.492 / 57.5 |  |
| 2 | 9.193 | 15.12 | air | asphere |
| 3 | 21.497 | 2 | 1.492 / 57.5 | asphere |
| 4 | -86.732 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.2002E-04 | -7.3636E-07 | 8.7704E-09 | -2.7476E-10 |
| 3 | 0 | 1.4299E-05 | 9.4688E-07 | -7.6869E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.54 |  | 0.0022 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.95 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.06 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The patent draws the light for a pupil of 4 mm diameter at the eye.
- The first term of surface 3 probably has the wrong sign in print: with -1.4299E-05 (it is negative
  in the other examples) rays also come together at the edge of the picture. It is kept as printed.
- The table was read by a program and not by a person.
