# Zoom viewfinder, angular magnification 0.43 to 1.34

- lens: US5694244A/embodiment-6
- source: US5694244A
- example: Embodiment 6, in text.md
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.43 to 1.34 times as large as
without it. The patent's title is "Real-image finder having variable power". Prisms are listed as
plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4 mm for drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d6 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 0.43 | 1.86 | 1.5 | 15.07 | 1.5 |
| 2 | 1.33 | 1.5 | 7.57 | 2.64 | 8.22 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.55 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | 29.773 | 1.5 | 1.58547 / 29.9 |  |
| 4 | 11 | 0 | air |  |
| 5 | 11 | 3.54 | 1.49176 / 57.4 |  |
| 6 | -15.844 | d6 | air | asphere |
| 7 | -7.387 | 1.4 | 1.49176 / 57.4 | asphere |
| 8 | 11.313 | d8 | air | asphere |
| 9 | 17.073 | 2.38 | 1.49176 / 57.4 |  |
| 10 | -10.765 | d10 | air | asphere |
| 11 | infinity | 0.2 | 1.49176 / 57.4 |  |
| 12 | infinity | 19.8 | air |  |
| 13 | 20.065 | 2 | 1.6668 / 33 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 18 | infinity | 4.4 | air |  |
| 19 | infinity | 34.14 | 1.80518 / 25.4 |  |
| 20 | infinity | 3.15 | air |  |
| 21 | 40.539 | 2.6 | 1.49176 / 57.4 | asphere |
| 22 | -21.196 | 2 | air |  |
| 23 | infinity | 1.2 | 1.49176 / 57.4 |  |
| 24 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.11E-04 | -2.63E-07 | 0 |
| 7 | 0 | 6.97E-04 | 4.286E-06 | 0 |
| 8 | 0 | -2.22E-04 | 1.862E-06 | 0 |
| 10 | 0 | 2.28E-04 | 1.12E-06 | 0 |
| 21 | 0 | -3.62E-05 | -2.85E-07 | 1.77E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.43 |  | 0.0055 | printed | head of the table |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.33 |  | 0.006 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| fe | focal length of surfaces 15 to 22 |  | 28.7 | mm | 0.11 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.00 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.01 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
