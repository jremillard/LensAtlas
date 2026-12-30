# Zoom viewfinder, angular magnification 0.463 to 1.87

- lens: US5687413A/embodiment-6-viewfinder
- source: US5687413A
- example: Embodiment 6, observing optical system, in text.md
- type: viewfinder
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 32.05 to 8.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd.: the eye looks through it and sees the scene 0.463 to
1.87 times as large as without it. The patent's title is "Camera having short entire length".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 7.5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d5 | d13 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 0.463 | 32.05 | 1.1108 | 20.955 | 3.8878 | 3.1074 | 11.5968 |
| 2 | 0.93 | 16.35 | 10.4363 | 9.3689 | 0.8964 | 20.7291 | 8.0301 |
| 3 | 1.87 | 8.15 | 22.9108 | 1.9822 | 0.6857 | 25.1816 | 6.9546 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.9459 | 1.95 | 1.80518 / 25.43 | element 1 |
| 2 | 46.7727 | 5.5 | 1.54771 / 62.83 | element 2 |
| 3 | -187.0984 | 0.1 | air |  |
| 4 | 31.6516 | 4 | 1.48749 / 70.2 | element 3 |
| 5 | 111.827 | d5 | air |  |
| 6 | 140.3216 | 1.5 | 1.816 / 46.62 | element 4 |
| 7 | 13.7791 | 4.2 | air |  |
| 8 | -31.137 | 1.2 | 1.741 / 52.68 | element 5 |
| 9 | 74.0456 | 0.2 | air |  |
| 10 | 26.6144 | 4 | 1.74077 / 27.79 | element 6 |
| 11 | -23.8562 | 1.05 | air |  |
| 12 | -19.4355 | 1.1 | 1.7725 / 49.66 | element 7 |
| 13 | 1861.7989 | d13 | air |  |
| 14 | 19.702 | 5.616 | 1.58913 / 61.18 | element 8, asphere |
| 15 | -24.8156 | 2.127 | air |  |
| 16 | -20.0077 | 1.2 | 1.80518 / 25.43 | element 9 |
| 17 | -85.9798 | 0.3 | air |  |
| 18 | infinity | 30 | 1.51633 / 64.15 | prism |
| 19 | infinity | d19 | air |  |
| 20 | 25.61 | 2.661 | 1.5254 / 56.25 | element 10, asphere |
| 21 | -90.6089 | d21 | air |  |
| 22 | 31.2583 | 4.5 | 1.5254 / 56.25 | element 11 |
| 23 | -48.2105 | 2.5 | air |  |
| 24 | -36.9005 | 1.5 | 1.58423 / 3.49 | element 12 |
| 25 | -73.6537 | d25 | air | asphere |
| 26 | infinity | 43 | 1.5254 / 56.25 | prism |
| 27 | infinity | 0.722 | air |  |
| 28 | 11.5482 | 3 | 1.5254 / 56.25 | element 13 |
| 29 | 473.4798 | 0.2 | air |  |
| 30 | 9.1612 | 2 | 1.5254 / 56.25 | element 14, asphere |
| 31 | 7.0575 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 1.6177 | -3.7456E-05 | -1.5014E-07 | 1.5456E-10 | -1.1587E-11 |
| 20 | 3 | -3.907E-05 | 1.8392E-08 | -4.5943E-09 | 3.9774E-11 |
| 25 | 0 | 4.1755E-05 | -1.0121E-06 | -1.5957E-11 | 8.6447E-11 |
| 30 | 0 | -7.0004E-05 | 1.0355E-07 | -4.4459E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence_1 | light behind the finder | position 1, object at infinity | -0.5 | dioptre | 0.05 | printed | text.md: the eyepiece is computed for an object distance of 2 m in reverse (-0.5 dioptre) |
| vergence_2 | light behind the finder | position 2, object at infinity | -0.5 | dioptre | 0.05 | printed | text.md: the eyepiece is computed for an object distance of 2 m in reverse (-0.5 dioptre) |
| vergence_3 | light behind the finder | position 3, object at infinity | -0.5 | dioptre | 0.05 | printed | text.md: the eyepiece is computed for an object distance of 2 m in reverse (-0.5 dioptre) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with -0.5, -0.5, -0.5 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
