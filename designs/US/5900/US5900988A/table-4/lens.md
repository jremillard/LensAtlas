# Zoom viewfinder, angular magnification 0.4978 to 1.84972

- lens: US5900988A/table-4
- source: US5900988A
- example: Table 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 29.3 to 7.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.4978 to
1.84972 times as large as without it. The patent's title is "Viewfinder having a high magnification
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 7.4 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.4978 | 29.3 | 23.27278 | 0.87722 |
| 2 | 0.95958 | not given | 9.02007 | 8.06612 |
| 3 | 1.84972 | 7.25 | 1.62623 | 21.92378 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.365 | 1.2 | 1.583 / 29.9 | element 1 |
| 2 | 19.607 | d2 | air | asphere |
| 3 | 44.172 | 2.2 | 1.4908 / 57.07 | element 2, asphere |
| 4 | -62.24 | 1.5 | air |  |
| 5 | 27.105 | 3.8 | 1.4908 / 57.07 | element 3 |
| 6 | -14.1957 | d6 | air |  |
| 7 | 84.3 | 1.2 | 1.583 / 29.9 | element 4 |
| 8 | 17.43 | 25 | air |  |
| 9 | 17.437 | 3.4 | 1.4908 / 57.07 | element 5, asphere |
| 10 | -44.895 | 6.8 | air |  |
| 11 | infinity | 1.2 | 1.52216 / 58.8 | glass plate or prism |
| 12 | infinity | 22 | air |  |
| 13 | 18.9 | 3.4 | 1.4908 / 57.07 | element 6, asphere |
| 14 | -30.32 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -4.78 | 0 | -5.49E-07 | 1.39E-08 | 0 |
| 3 | -36 | -1.11E-04 | -1.1E-06 | 6.44E-09 | -1.04E-10 |
| 9 | -2.3 | 0 | 0 | 0 | 0 |
| 13 | -2 | 0 | 0 | -5E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.4978 |  | 0.01 | printed | Table 4 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.95958 |  | 0.0192 | printed | Table 4 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.84972 |  | 0.037 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses kappa = K + 1.
- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
