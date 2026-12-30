# Zoom viewfinder, angular magnification 0.49021 to 1.87427

- lens: US5900988A/table-1
- source: US5900988A
- example: Table 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.35 to 6.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.49021 to
1.87427 times as large as without it. The patent's title is "Viewfinder having a high magnification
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 7.5 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.49021 | 27.35 | 23.79894 | 0.70105 |
| 2 | 0.95854 | not given | 9.22733 | 8.15323 |
| 3 | 1.87427 | 6.65 | 1.77516 | 22.72484 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.7825 | 1.2 | 1.5711 / 33.59 | element 1 |
| 2 | 19.3217 | d2 | air | asphere |
| 3 | 32.4528 | 2.4 | 1.4915 / 57.82 | element 2, asphere |
| 4 | -56.3885 | 1.5 | air |  |
| 5 | 29.6151 | 3.7 | 1.4915 / 57.82 | element 3 |
| 6 | -15.7439 | d6 | air |  |
| 7 | 97.1142 | 1.2 | 1.5711 / 33.59 | element 4 |
| 8 | 17.6443 | 25 | air |  |
| 9 | 17.1872 | 3.6 | 1.4915 / 57.82 | element 5, asphere |
| 10 | -46.9183 | 6.7 | air |  |
| 11 | infinity | 1 | 1.52216 / 58.8 | glass plate or prism |
| 12 | infinity | 1 | air |  |
| 13 | infinity | 37.215 | 1.804581 / 25.5 | glass plate or prism |
| 14 | infinity | 0.8 | air |  |
| 15 | 21 | 3.2 | 1.4915 / 57.82 | element 6, asphere |
| 16 | -27.18 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 2 | -4.5313 | -5.5017E-07 | 1.2487E-08 | 1.5513E-17 |
| 3 | -36.3586 | -2.6659E-06 | 6.3299E-08 | -9.2793E-10 |
| 9 | -2.3 | 0 | 0 | 0 |
| 15 | -2.7 | 0 | -6E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.49021 |  | 0.0098 | printed | Table 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.95854 |  | 0.0192 | printed | Table 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.87427 |  | 0.0375 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses kappa = K + 1.
- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
