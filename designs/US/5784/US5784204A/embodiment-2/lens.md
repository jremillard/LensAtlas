# Zoom viewfinder, angular magnification 0.32 to 0.57

- lens: US5784204A/embodiment-2
- source: US5784204A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 26.65 to 14.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.32 to 0.57 times as large as without it. The patent's title is "Variable magnification
viewfinder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.3 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.32 | 26.65 | 7.96 | 2.85 | 4.34 |
| 2 | 0.443 | 18.55 | 4.445 | 8.155 | 2.551 |
| 3 | 0.57 | 14.2 | 2.676 | 11.474 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.349 | 1.5 | 1.49176 / 57.4 | element 1 |
| 2 | 15.907 | d2 | air |  |
| 3 | 10.234 | 4 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -11.063 | d4 | air |  |
| 5 | 83.297 | 3 | 1.49176 / 57.4 | element 3 |
| 6 | -7.819 | d6 | air | asphere |
| 7 | -8.45 | 1 | 1.49176 / 57.4 | element 4 |
| 8 | -10.3 | 0.8 | air |  |
| 9 | infinity | 0.75 | 1.5168 / 64.2 | element 5 |
| 10 | infinity | 0.55 | 1.5168 / 64.2 | element 6 |
| 11 | infinity | 0.95 | air |  |
| 12 | infinity | 27.2 | 1.49176 / 57.2 | element 7 |
| 13 | infinity | 0.2 | 1.5168 / 64.2 | element 8 |
| 14 | infinity | 2.78 | air |  |
| 15 | infinity | 0 | air |  |
| 16 | 24.262 | 4 | 1.49176 / 57.4 | element 9, asphere |
| 17 | -21.871 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.758557297 | -9.737447786864E-04 | 7.854134965352E-05 | -6.690230534802E-06 | 1.820844842439E-07 |
| 6 | -7.9001142174 | -8.923736804123E-04 | 3.209153428591E-05 | -2.505562753186E-07 | -1.09922797313E-08 |
| 16 | -8.1755741885 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 17 mm behind the last surface | 0.32 |  | 0.0064 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 17 mm behind the last surface | 0.57 |  | 0.0142 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness of the table, 17 mm (EP), is the distance to the pupil of the eye.
- The light leaves with 0.0, 0.0, 0.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
