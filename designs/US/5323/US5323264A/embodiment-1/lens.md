# Zoom viewfinder, angular magnification 0.35 to 0.64

- lens: US5323264A/embodiment-1
- source: US5323264A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.35 to 0.64 times as large as
without it. The patent's title is "Real image mode variable magnification finder optical system".
Prisms are listed as plane blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.35 | 26.45 | 8.035 | 1 |
| 2 | not given | not given | 5.837 | 2.551 |
| 3 | 0.64 | 14.05 | 3.871 | 5.086 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.4731 | 1 | 1.58423 / 30.49 |  |
| 2 | 4.8006 | d2 | air | asphere |
| 3 | 6.0446 | 2.965 | 1.49241 / 57.66 | asphere |
| 4 | -6.1606 | d4 | air |  |
| 5 | 16.3537 | 1 | 1.58423 / 30.49 |  |
| 6 | 6.0935 | 14 | air | asphere |
| 7 | 11.8939 | 2.806 | 1.49241 / 57.66 |  |
| 8 | -22.1551 | 1 | air |  |
| 9 | infinity | 32.5 | 1.49241 / 57.66 |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 17.2118 | 2.004 | 1.49241 / 57.66 | asphere |
| 12 | -36.2612 | 15 | air |  |
| 13 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.4081E-03 | 1.6586E-04 | -1.1584E-05 |
| 3 | 0 | -2.0058E-03 | 1.127E-05 | -2.1081E-06 |
| 6 | 0 | 9.1304E-04 | 2.5504E-05 | -3.4333E-06 |
| 11 | 0 | -9.0149E-05 | 3.3791E-06 | -7.6166E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.35 |  | 0.0055 | printed | head of the table |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.64 |  | 0.0055 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 dioptres (1/m; negative: as from an object in front
  of the eye). One wrong radius would change that by much more, so it checks the whole table.
- Real rays through a pupil of 2 mm diameter leave within 0.17 dioptres of that.
- Object: The distance of the object is not printed. 3000 mm is taken because the light then leaves
  with the same convergence, -0.50 dioptres, at every position.
- The table was read by a program and not by a person.
