# Zoom viewfinder, angular magnification 0.39 to 1.04

- lens: US6867917B1/embodiment-14
- source: US6867917B1
- example: Embodiment 14, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.39 to 1.04 times as large as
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
| 1 | 0.38 | 13.7 | 7.6 |
| 2 | 1.03 | 3.79 | 17.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.852 | 1.3 | 1.58547 / 29.9 | asphere |
| 2 | 8.863 | d2 | air |  |
| 3 | 8 | 2.2 | 1.49176 / 57.4 | asphere |
| 4 | -10.382 | d4 | air |  |
| 5 | -53.863 | 1.4 | 1.49176 / 57.4 | asphere |
| 6 | 7.792 | 8.07 | air |  |
| 7 | 28.617 | 4 | 1.49176 / 57.4 |  |
| 8 | -10.665 | 7.91 | air | asphere |
| 9 | infinity | 28 | 1.49176 / 57.4 |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 18.829 | 2.5 | 1.49176 / 57.4 | asphere |
| 12 | -59.958 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 4.15E-04 | -7.26E-06 |
| 3 | 0 | -7.41E-04 | 4.46E-06 |
| 5 | 0 | -9.85E-04 | -2.94E-06 |
| 8 | 0 | -2E-04 | 3.44E-06 |
| 11 | 0 | -5.76E-05 | -2.01E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.38 |  | 0.006 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.03 |  | 0.0088 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -0.99 | 1/m | 0.088 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.97 to -0.91 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.31 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with the printed dioptres at every position.
- The printed magnification is fo/fe, the ratio of the focal lengths. Seen from the eye it is 1 to 3
  percent smaller, because the eyepiece is set to about -1 dioptre.
- The table was read by a program and not by a person.
