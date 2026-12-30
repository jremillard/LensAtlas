# Zoom viewfinder, angular magnification 0.401 to 0.9

- lens: US5917650A/embodiment-4
- source: US5917650A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.1 to 11.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.401 to 0.9 times as large as without it. The patent's title is "Variable magnification finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 3.6 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d3 | d5 | d10 |
|---|---|---|---|---|---|
| 1 | 0.401 | 27.1 | 3.349 | 18.972 | 15.286 |
| 2 | 0.574 | 13.9 | 9.395 | 8.377 | 19.836 |
| 3 | 0.9 | 11.85 | 8.494 | 2 | 27.111 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.176 | 2.16 | 1.84666 / 23.8 | element 1 |
| 2 | infinity | 0.8 | 1.53172 / 48.8 | element 2 |
| 3 | 8.641 | d3 | air |  |
| 4 | -20.513 | 1 | 1.492 / 57.4 | element 3 |
| 5 | 106.938 | d5 | air | asphere |
| 6 | -106.938 | 1 | 1.492 / 57.4 | element 4, asphere |
| 7 | -38.542 | 0.1 | air |  |
| 8 | 21.393 | 4.42 | 1.48749 / 70.4 | element 5 |
| 9 | -7.692 | 0.8 | 1.84666 / 23.8 | element 6 |
| 10 | -10.2 | d10 | air |  |
| 11 | 13.602 | 4.5 | 1.492 / 57.4 | element 7, asphere |
| 12 | 34.704 | 5.13 | air |  |
| 13 | infinity | 26.4 | 1.5168 / 64.2 | element 8 |
| 14 | infinity | 2.2 | air |  |
| 15 | 30.292 | 4.47 | 1.67003 / 47.2 | element 9 |
| 16 | -8.184 | 1 | 1.74077 / 27.8 | element 10 |
| 17 | -24.237 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 419.31376 | -1.7231628E-04 | 3.7534386E-06 | -2.061398E-07 | 2.8579942E-09 |
| 6 | -70.554042 | -2.2960926E-04 | 4.3988689E-06 | -1.6777814E-07 | 1.4003472E-09 |
| 11 | -0.1830492 | -2.1826019E-04 | 1.1291829E-05 | -5.6362619E-07 | 7.9546903E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.401 |  | 0.008 | printed | Embodiment 4 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.9 |  | 0.018 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness of the table is taken as the distance to the pupil of the eye.
- Damaged numbers in the text of the aspheric table: A6 of surface 6 "0.43988689E-S" is read as E-5;
  A4 of surface 5 "-0.1723162BE-3" is read as -0.17231628E-3.
- The heading "ninth surface" of the aspheric table means the lens behind the third group, which is
  surface 11 in this table, and the space printed as d8 is the one behind surface 10.
- The light leaves with 0.0, 0.0, 0.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
