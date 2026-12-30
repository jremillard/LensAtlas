# Zoom viewfinder, angular magnification 0.37 to 0.59

- lens: US6278544B1/table-1
- source: US6278544B1
- example: Table 1, in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.37 to 0.59 times as large as
without it. The patent's title is "Real-image zoom finder optical system". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.8 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | half field (deg) | d2 | d6 | d10 |
|---|---|---|---|---|
| 1 | 17.15 | 1.5 | 13.01 | 19.65 |
| 2 | 13.8 | 3.28 | 7.55 | 23.32 |
| 3 | 11.05 | 3 | 3 | 28.16 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.85 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | 36.742 | 2.25 | 1.49176 / 57.4 | asphere |
| 4 | 7.409 | 8.04 | air |  |
| 5 | -11.285 | 2.2 | 1.49176 / 57.4 |  |
| 6 | -11.776 | d6 | air |  |
| 7 | 13.559 | 4.3 | 1.49176 / 57.4 |  |
| 8 | -9.171 | 0.2 | air |  |
| 9 | -9.468 | 2.25 | 1.58547 / 29.9 |  |
| 10 | -24.562 | d10 | air | asphere |
| 11 | -9.593 | 2 | 1.58547 / 29.9 | asphere |
| 12 | -14.62 | 0.2 | air |  |
| 13 | 16.609 | 5 | 1.49176 / 57.4 | asphere |
| 14 | -115.668 | 4.85 | air | asphere |
| 15 | 40.673 | 3 | 1.49176 / 57.4 |  |
| 16 | infinity | 5 | air |  |
| 17 | infinity | 45.28 | 1.49176 / 57.4 |  |
| 18 | infinity | 3.25 | air |  |
| 19 | 17.337 | 4.16 | 1.49176 / 57.4 | asphere |
| 20 | -70.428 | 3.91 | air |  |
| 21 | 27.147 | 1.4 | 1.58547 / 29.9 |  |
| 22 | 17.615 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 6.551E-05 | 0 |
| 10 | 0 | 1.083E-04 | 0 |
| 11 | 0 | 1.097E-04 | 0 |
| 13 | 0 | -3.568E-05 | 0 |
| 14 | 0 | 3.48E-05 | 0 |
| 19 | 0 | -3.75E-05 | 6.122E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.14 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.95 to -0.88 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.10 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
