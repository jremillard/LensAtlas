# Zoom viewfinder, angular magnification 0.5 to 1.65

- lens: US5225927A/example-6
- source: US5225927A
- example: Example 6, in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.5 to 1.65 times as large as without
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | half field (deg) | d3 | d7 | d10 |
|---|---|---|---|---|
| 1 | 26.1 | 1.2 | 9.2 | 0.5 |
| 2 | 7.3 | 8.37 | 1.95 | 6.13 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.417 | 1.5 | 1.5927 / 35.3 | asphere |
| 2 | 9.534 | 4.95 | 1.48749 / 70.2 |  |
| 3 | -130.372 | d3 | air |  |
| 4 | -13.458 | 1.5 | 1.49186 / 57.4 |  |
| 5 | 2.606 | 1.3 | air | asphere |
| 6 | 4.593 | 1.5 | 1.7495 / 35.3 |  |
| 7 | 7.081 | d7 | air |  |
| 8 | 7.485 | 1 | 1.834 / 37.2 |  |
| 9 | 4.59 | 1.8 | 1.48749 / 70.2 |  |
| 10 | -10.131 | d10 | air |  |
| 11 | 13.939 | 8 | 1.49186 / 57.4 | asphere |
| 12 | 27.368 | 9.3 | air |  |
| 13 | 8.982 | 32 | 1.49186 / 57.4 |  |
| 14 | -14.311 | 1 | air |  |
| 15 | 12.498 | 3.5 | 1.589 / 48.6 |  |
| 16 | -9.592 | 1 | 1.69895 / 30.1 |  |
| 17 | 25.866 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.21261354 | 9.7935539E-06 | 0 | 1.0671989E-09 |
| 5 | -0.67136337 | 0 | 5.2313432E-05 | 0 |
| 11 | -2.0726593 | 0 | -6.4584433E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_4 | 100 divided by the focal length of surfaces 11 to 12 |  | 2.071 | 1/mm | 0.0083 | printed | printed with the table as 100/f4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of 0.00 to 0.01 dioptres (1/m; negative: as from an object in
  front of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Aperture: the head of the table prints an exit pupil ("eye ring") of 4 mm diameter. Its place, the
  eye, is not printed.
- US4992809A has the same example with minus signs before A4 and A8 of surface 1 and A6 of surface
  5. Rays come together with both.
- The table was read by a program and not by a person.
