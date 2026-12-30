# Zoom viewfinder, angular magnification 0.44762 to 2.01401

- lens: US5900988A/table-6
- source: US5900988A
- example: Table 6 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 29.4 to 6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.44762 to
2.01401 times as large as without it. The patent's title is "Viewfinder having a high magnification
ratio".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 8.1 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.44762 | 29.4 | 25.31158 | 0.68843 |
| 2 | 0.94947 | not given | 8.94245 | 8.40542 |
| 3 | 2.01401 | 6 | 1.22546 | 24.77454 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.597 | 1.1 | 1.583 / 29.9 | element 1 |
| 2 | 19.102 | d2 | air | asphere |
| 3 | 26.408 | 1.4 | 1.4908 / 57.07 | element 2, asphere |
| 4 | 79.594 | 1.2 | air |  |
| 5 | 23.195 | 4.2 | 1.4908 / 57.07 | element 3 |
| 6 | -11.9087 | d6 | air |  |
| 7 | 64.645 | 1.1 | 1.583 / 29.9 | element 4 |
| 8 | 15.883 | 25 | air |  |
| 9 | 18.96 | 3 | 1.4908 / 57.07 | element 5, asphere |
| 10 | -30.503 | 6 | air |  |
| 11 | infinity | 1.2 | 1.52216 / 58.8 | glass plate or prism |
| 12 | infinity | 22 | air |  |
| 13 | 18.9 | 3.4 | 1.4908 / 57.07 | element 6, asphere |
| 14 | -30.32 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.95 | 0 | 0 | 0 | -7.32E-09 | 0 | 0 | 0 |
| 3 | -71.4 | -7.35E-04 | 2.23E-04 | -2.17E-05 | 9.03E-07 | -2.88E-08 | 5.3E-10 | -4.4E-12 |
| 9 | -4.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -2 | 0 | 0 | 0 | -5E-10 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.44762 |  | 0.009 | printed | Table 6 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.94947 |  | 0.019 | printed | Table 6 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 2.01401 |  | 0.0403 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints -7.3200 x 10^-8 for C8 of surface 2. With 10^-9, as in table 7, the light to the
  edge of the field stays at -1 dioptre (within 1); with 10^-8 it is off by up to 15 dioptres.
- The patent uses kappa = K + 1.
- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
