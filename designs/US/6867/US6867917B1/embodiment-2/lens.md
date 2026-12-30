# Zoom viewfinder, angular magnification 0.38 to 1.05

- lens: US6867917B1/embodiment-2
- source: US6867917B1
- example: Embodiment 2, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.38 to 1.05 times as large as
without it. The patent's title is "Real-image finder optical system". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.1 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.39 | 13.8 | 10.8 |
| 2 | 1.06 | 2.68 | 21.91 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.58 | 1.3 | 1.58547 / 29.9 | asphere |
| 2 | 10.953 | d2 | air |  |
| 3 | 8.061 | 2.1 | 1.49176 / 57.4 | asphere |
| 4 | -13.422 | d4 | air |  |
| 5 | -11.954 | 1.5 | 1.49176 / 57.4 | asphere |
| 6 | -10 | 3.12 | air |  |
| 7 | infinity | 2 | 1.49176 / 57.4 |  |
| 8 | infinity | 2 | air |  |
| 9 | 26.481 | 2.7 | 1.49176 / 57.4 |  |
| 10 | -11.829 | 1.28 | air | asphere |
| 11 | infinity | 28 | 1.49176 / 57.4 |  |
| 12 | infinity | 1.5 | air |  |
| 13 | 12.62 | 2.5 | 1.49176 / 57.4 | asphere |
| 14 | 272.738 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 3.43E-04 | -5.48E-06 |
| 3 | 0 | -5.75E-04 | -2.31E-06 |
| 5 | 0 | -1.62E-03 | 1.76E-05 |
| 10 | 0 | 3.38E-04 | -2.64E-06 |
| 13 | 0 | -8.73E-05 | -5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.39 |  | 0.01 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.06 |  | 0.014 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.06 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.00 to -0.93 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.20 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with the printed dioptres at every position.
- The printed magnification is fo/fe, the ratio of the focal lengths. Seen from the eye it is 1 to 3
  percent smaller, because the eyepiece is set to about -1 dioptre.
- The table was read by a program and not by a person.
