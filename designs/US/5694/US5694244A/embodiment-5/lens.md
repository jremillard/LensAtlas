# Zoom viewfinder, angular magnification 0.44 to 1.37

- lens: US5694244A/embodiment-5
- source: US5694244A
- example: Embodiment 5, in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.44 to 1.37 times as large as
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.1 mm for
  drawings.
- Field: not given in the lens table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.44 | 1.5 | 1.5 | 15.45 | 1.6 |
| 2 | not given | 1.65 | 4.43 | 8.94 | 5.04 |
| 3 | 1.36 | 1.5 | 6.97 | 2.45 | 9.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.55 | 1.49176 / 57.4 |  |
| 2 | infinity | d2 | air |  |
| 3 | 33.227 | 2.5 | 1.49176 / 57.4 |  |
| 4 | -16.869 | d4 | air | asphere |
| 5 | -8.803 | 1.4 | 1.58547 / 29.9 | asphere |
| 6 | 13.496 | d6 | air | asphere |
| 7 | 13.873 | 2.7 | 1.49176 / 57.4 |  |
| 8 | -13.011 | d8 | air | asphere |
| 9 | infinity | 0.2 | 1.49176 / 57.4 |  |
| 10 | infinity | 19.9 | air |  |
| 11 | 17.649 | 2 | 1.6668 / 33 |  |
| 12 | infinity | 0.8 | air |  |
| 13 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 16 | infinity | 4.4 | air |  |
| 17 | infinity | 34.14 | 1.80518 / 25.4 |  |
| 18 | infinity | 3.15 | air |  |
| 19 | 19.15 | 2.6 | 1.49176 / 57.4 | asphere |
| 20 | -46.906 | 2 | air |  |
| 21 | infinity | 1.2 | 1.49176 / 57.4 |  |
| 22 | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.068E-04 | -1.85E-07 | 0 |
| 5 | 0 | 5.83E-04 | -8.82E-07 | 0 |
| 6 | 0 | -5.1E-06 | -1.262E-06 | 0 |
| 8 | 0 | 2.257E-04 | 1.144E-06 | 0 |
| 19 | 0 | -5.01E-05 | -3.05E-07 | 1.89E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.44 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.36 |  | 0.0091 | printed | head of the table |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye 15 mm behind the last surface, every position | -1 | 1/m | 0.06 | printed | printed with the table |
| fe | focal length of surfaces 13 to 20 |  | 28.02 | mm | 0.11 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance is not read from the patent. 3000 mm is taken because the light then leaves
  with nearly the same convergence at every position.
- The light leaves with a convergence of -1.02 to -0.99 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.03 dioptres of that.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by a program and not by a person.
