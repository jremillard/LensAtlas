# Zoom viewfinder, angular magnification 0.46 to 1.2

- lens: US5225927A/example-1
- source: US5225927A
- example: Example 1, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.46 to 1.2 times as large as without
it. The patent's title is "Real image type finder having cemented lens with at least one resin lens
element". Prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | half field (deg) | d3 | d7 | d10 |
|---|---|---|---|---|
| 1 | 26.1 | 1.02 | 8.69 | 0.5 |
| 2 | 9.7 | 5.86 | 0.5 | 3.84 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.441 | 1.5 | 1.58547 / 29.9 | asphere |
| 2 | 13.68 | 4.3 | 1.49186 / 57.4 |  |
| 3 | -20.132 | d3 | air | asphere |
| 4 | -11.166 | 1.5 | 1.49186 / 57.4 |  |
| 5 | 3.008 | 1.12 | air | asphere |
| 6 | 5.175 | 2.05 | 1.49186 / 57.4 |  |
| 7 | 14.372 | d7 | air |  |
| 8 | 9.6 | 1.5 | 1.58547 / 29.9 |  |
| 9 | 5 | 2.33 | 1.49186 / 57.4 |  |
| 10 | -6.93 | d10 | air | asphere |
| 11 | -12.45 | 7.5 | 1.49186 / 57.4 |  |
| 12 | -12 | 12.2 | air |  |
| 13 | 10.154 | 28.03 | 1.49186 / 57.4 |  |
| 14 | infinity | 0.2 | air |  |
| 15 | 20.982 | 2.55 | 1.49186 / 57.4 | asphere |
| 16 | -17.287 |  | air |  |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -6.7843531 | 0 |
| 3 | -1.114375 | 5.8584883E-07 |
| 5 | -0.87868797 | -3.0098075E-05 |
| 10 | -1.4044499 | 2.0915375E-05 |
| 15 | -6.6340567 | -2.4104055E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_4 | 100 divided by the focal length of surfaces 11 to 12 |  | 0.962 | 1/mm | 0.0038 | printed | printed with the table as 100/f4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.01 to 0.02 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.18 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Aperture: the head of the table prints an exit pupil ("eye ring") of 4 mm diameter. Its place, the
  eye, is not printed.
- K of surface 15 is printed as -0.66340567 x 10^1. US4992809A has the same example with 10^-1. Rays
  come together with both.
- The table was read by a program and not by a person.
