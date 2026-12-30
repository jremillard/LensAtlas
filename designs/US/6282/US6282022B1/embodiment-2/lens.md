# Viewfinder, angular magnification 0.38

- lens: US6282022B1/embodiment-2
- source: US6282022B1
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder: the eye looks through it and sees the scene 0.38 times as large as without it. The
patent's title is "Real-image finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.1 mm for
  drawings.
- Half field: 28.79 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.187 | 1.4 | 1.58547 / 29.9 | asphere |
| 2 | 6.693 | 13.83 | air | asphere |
| 3 | 10.82 | 2.6 | 1.49176 / 57.4 | asphere |
| 4 | -11.487 | 16.767 | air |  |
| 5 | 10.626 | 2.5 | 1.49176 / 57.4 |  |
| 6 | infinity | 1.1 | air |  |
| 7 | infinity | 4.8 | 1.49176 / 57.4 |  |
| 8 | infinity | 4.8 | 1.49176 / 57.4 |  |
| 9 | infinity | 1.1 | air |  |
| 10 | infinity | 3 | 1.49176 / 57.4 |  |
| 11 | infinity | 6.5 | 1.49176 / 57.4 |  |
| 12 | infinity | 4.8 | 1.49176 / 57.4 |  |
| 13 | infinity | 4.8 | 1.49176 / 57.4 |  |
| 14 | infinity | 0.2 | air |  |
| 15 | infinity | 4.8 | 1.49176 / 57.4 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | 9 | 2.5 | 1.49176 / 57.4 | asphere |
| 18 | 31.565 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.0387E-03 | 2.043E-05 | -1E-07 |
| 2 | 0 | -2.0112E-03 | 2.352E-05 | 0 |
| 3 | 0 | -6.619E-04 | 4.636E-05 | 0 |
| 17 | 0 | -1.6896E-04 | -4.868E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface | -1.009 | 1/m | 0.6 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.51 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.07 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: the patent does not print the distance. 2000 mm is taken as in Embodiment 3.
- The printed rows 12 to 16 (4.8 glass, 4.8 glass, 0.2 air, 4.8 glass, 0.2 air) give -0.51 dioptres
  and not the printed -1.009. Probably 3.0 glass, 1.1 air, 4.8 glass, 4.8 glass, 0.2 air was meant,
  as in Table 1. That gives -1.01. The rows are kept as printed.
- The table was read by a program and not by a person.
