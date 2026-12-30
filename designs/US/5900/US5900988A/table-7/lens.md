# Zoom viewfinder, angular magnification 0.44765 to 2.0136

- lens: US5900988A/table-7
- source: US5900988A
- example: Table 7 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 29 to 5.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.44765 to
2.0136 times as large as without it. The patent's title is "Viewfinder having a high magnification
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

| position | angular magnification | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 0.44765 | 29 | 25.47181 | 0.72819 | 25 |
| 2 | 0.94941 | not given | 11.21118 | 4.25913 | 35.72969 |
| 3 | 2.0136 | 5.95 | 1.30146 | 24.8985 | 25.00004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.83 | 1.1 | 1.583 / 29.9 | element 1 |
| 2 | 18.883 | d2 | air | asphere |
| 3 | 26.6 | 1.4 | 1.4908 / 57.07 | element 2, asphere |
| 4 | 78.174 | 1.2 | air |  |
| 5 | 23.274 | 4.2 | 1.4908 / 57.07 | element 3 |
| 6 | -11.9087 | d6 | air |  |
| 7 | 69.615 | 1.1 | 1.583 / 29.9 | element 4 |
| 8 | 16.113 | d8 | air |  |
| 9 | 19.014 | 3.4 | 1.4908 / 57.07 | element 5, asphere |
| 10 | -30.32 | 6 | air |  |
| 11 | infinity | 1.2 | 1.52216 / 58.8 | glass plate or prism |
| 12 | infinity | 22 | air |  |
| 13 | 18.9 | 3.4 | 1.4908 / 57.07 | element 6, asphere |
| 14 | -30.32 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.98 | 0 | 0 | 0 | -4.285E-09 | 0 | 0 | 0 |
| 3 | -72.93 | -7.35E-04 | 2.194E-04 | -2.156E-05 | 9.031E-07 | -2.878E-08 | 5.3E-10 | -4.4E-12 |
| 9 | -4.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -2 | 0 | 0 | 0 | -5E-10 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.44765 |  | 0.009 | printed | Table 7 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.94941 |  | 0.019 | printed | Table 7 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 2.0136 |  | 0.0403 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses kappa = K + 1.
- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
