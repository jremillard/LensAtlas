# Zoom viewfinder, angular magnification 0.44 to 2.48

- lens: US5627618A/embodiment-5
- source: US5627618A
- example: Embodiment 5 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.19 to 4.77
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom viewfinder by Minolta Camera Kabushiki Kaisha: the eye looks through it and sees the scene
0.44 to 2.48 times as large as without it. The patent's title is "Compact high-zoom-ratio real-image
finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 9.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.44 | 25.19 | 0.5 | 5.2 | 8.7 |
| 2 | 1.044 | not given | 6.117 | 2.028 | 6.255 |
| 3 | 2.48 | 4.77 | 8.477 | 5.418 | 0.535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.118 | 3.5 | 1.49329 / 57.64 | element 1 |
| 2 | -23.763 | d2 | air | asphere |
| 3 | -22.594 | 1 | 1.49329 / 57.64 | element 2 |
| 4 | 6.794 | d4 | air | asphere |
| 5 | -7.351 | 1 | 1.58752 / 30.24 | element 3 |
| 6 | 38.373 | d6 | air |  |
| 7 | 10.224 | 3.3 | 1.49329 / 57.64 | element 4, asphere |
| 8 | -7.471 | 17.652 | air | asphere |
| 9 | 32.5 | 26.126 | 1.58752 / 30.24 | prism |
| 10 | infinity | 0.5 | air |  |
| 11 | 21.005 | 2 | 1.49329 / 57.64 | element 5 |
| 12 | -15.01 | 0 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.33E-04 | -6.12E-07 | 1.31E-09 |
| 4 | -2.469 | 0 | 0 | 0 |
| 7 | -4.168 | 0 | 0 | 0 |
| 8 | -1.206 | 0 | 0 | 0 |
| 12 | -3 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.44 |  | 0.0088 | printed | Embodiment 5 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.044 |  | 0.0209 | printed | Embodiment 5 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 2.48 |  | 0.0496 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with -1.0, -1.0, -0.5 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by an AI from the text of the patent and traced before it was taken.
