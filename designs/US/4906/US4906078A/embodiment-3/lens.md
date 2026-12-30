# Zoom viewfinder, angular magnification 0.45 to 1.15

- lens: US4906078A/embodiment-3
- source: US4906078A
- example: Embodiment 3, in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: program

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.45 to 1.15 times as large as
without it. The patent's title is "Variable magnification viewfinder". Prisms are listed as plane
blocks of glass, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.4 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d2 | d7 | d9 |
|---|---|---|---|
| 1 | 25.92 | 0.5 | 14.89 |
| 2 | 13.19 | 15.76 | 12.36 |
| 3 | 1.6 | 29 | 10.71 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1160.75 | 1.2 | 1.49216 / 57.5 |  |
| 2 | 23.21 | d2 | air |  |
| 3 | 23.38 | 3.5 | 1.60311 / 60.7 |  |
| 4 | -18 | 1 | 1.6727 / 32.1 |  |
| 5 | 28.934 | 0.5 | air |  |
| 6 | 29.4 | 3 | 1.49216 / 57.5 | asphere |
| 7 | -20.179 | d7 | air |  |
| 8 | 27.49 | 3 | 1.49216 / 57.5 |  |
| 9 | -27.967 | d9 | air | asphere |
| 10 | infinity | 33 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 2.6 | 1.49216 / 57.5 |  |
| 13 | -22.96 | 0.5 | air |  |
| 14 | 30.03 | 2.8 | 1.51633 / 64.15 |  |
| 15 | -15.87 | 1.2 | 1.60342 / 38.01 |  |
| 16 | -77.9 | 15 | air |  |
| 17 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 6 | 0 | -1.12E-09 | -6.44E-07 | 3.7E-09 |
| 9 | 0 | 5.48E-05 | -1.87E-07 | -8.1E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fii | focal length of surfaces 6 to 7 |  | 24.8 | mm | 0.099 | printed | printed with the table |
| fi_1 | focal length of surfaces 1 to 9 | position 1 | 11.119 | mm | 0.05 | printed | printed with the table |
| fi_3 | focal length of surfaces 1 to 9 | position 3 | 28.35 | mm | 0.12 | printed | printed with the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -0.50 to -0.49 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.12 dioptres of that.
- The meaning of the letters of the aspheric table was chosen so that real rays come together.
- The table was read by a program and not by a person.
