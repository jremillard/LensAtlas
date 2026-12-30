# Zoom viewfinder, angular magnification 0.404 to 0.898

- lens: US5917650A/embodiment-2
- source: US5917650A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.1 to 11.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Samsung Aerospace Industries, Ltd.: the eye looks through it and sees the scene
0.404 to 0.898 times as large as without it. The patent's title is "Variable magnification finder".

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

| position | angular magnification | half field (deg) | d3 | d5 | d8 |
|---|---|---|---|---|---|
| 1 | 0.404 | 27.1 | 2.962 | 19.505 | 15.497 |
| 2 | 0.571 | 13.9 | 9 | 8.915 | 20.048 |
| 3 | 0.898 | 11.85 | 7.967 | 2.5 | 27.497 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.666 | 1.74 | 1.78472 / 25.7 | element 1 |
| 2 | 96.194 | 0.8 | 1.48749 / 70.4 | element 2 |
| 3 | 9.218 | d3 | air |  |
| 4 | -40.89 | 2.15 | 1.492 / 57.4 | element 3 |
| 5 | 36.369 | d5 | air | asphere |
| 6 | 14.526 | 4.64 | 1.492 / 57.4 | element 4, asphere |
| 7 | -7.692 | 0.8 | 1.84666 / 23.8 | element 5 |
| 8 | -10.728 | d8 | air |  |
| 9 | 13.312 | 4.5 | 1.492 / 57.4 | element 6, asphere |
| 10 | 31.676 | 5.12 | air |  |
| 11 | infinity | 26.4 | 1.5168 / 64.2 | element 7 |
| 12 | infinity | 2.2 | air |  |
| 13 | 30.292 | 4.47 | 1.67003 / 47.2 | element 8 |
| 14 | -8.184 | 1 | 1.74077 / 27.8 | element 9 |
| 15 | -24.237 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.61041081 | -2.9145657E-04 | -1.1035981E-05 | 1.421752E-06 | -6.7993762E-08 |
| 6 | -15.643027 | 3.7409431E-04 | -9.2771152E-06 | 1.4501134E-07 | -9.864123E-10 |
| 9 | -0.21607242 | -1.2394355E-04 | 1.8165015E-05 | -1.0712869E-06 | 1.7124611E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.404 |  | 0.0081 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 19 mm behind the last surface | 0.898 |  | 0.018 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness of the table is taken as the distance to the pupil of the eye.
- The light leaves with 0.0, 0.1, 0.2 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
