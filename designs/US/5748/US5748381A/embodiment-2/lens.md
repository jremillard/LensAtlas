# Zoom viewfinder, angular magnification 0.38 to 1.24

- lens: US5748381A/embodiment-2
- source: US5748381A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.1 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Ricoh Company, Ltd.: the eye looks through it and sees the scene 0.38 to 1.24
times as large as without it. The patent's title is "Real image type zoom finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 5 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 0.38 | 24.1 | 2.4 | 8.88 | 2.04 | 1.27 |
| 2 | 0.69 | not given | 6.49 | 4.79 | 0.38 | 2.93 |
| 3 | 1.24 | 8.2 | 10.78 | 0.5 | 2.06 | 1.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1653.65 | 1.99 | 1.492 / 58 | element 1 |
| 2 | -10.7 | d2 | air | asphere |
| 3 | -5.9 | 1.2 | 1.492 / 58 | element 2, asphere |
| 4 | 8.13 | d4 | air |  |
| 5 | 8.97 | 2.63 | 1.492 / 58 | element 3 |
| 6 | -22.82 | d6 | air |  |
| 7 | 8.51 | 1.67 | 1.492 / 58 | element 4 |
| 8 | 31.83 | d8 | air | asphere |
| 9 | infinity | 16.4 | 1.585 / 29 | prism |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 1.4 | 1.517 / 64.2 | liquid crystal display plate |
| 12 | infinity | 0.43 | air |  |
| 13 | 9.83 | 34.2 | 1.492 / 58 | prism, asphere |
| 14 | infinity | 0.3 | air |  |
| 15 | 13.43 | 2 | 1.492 / 58 | element 5, asphere |
| 16 | -124.39 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.515 | 2.15E-05 | 1.25E-05 | -3.47E-07 | 2.28E-09 |
| 3 | -8.685 | -2.45E-03 | 3.11E-04 | -1.49E-05 | 2.91E-07 |
| 8 | 40.52 | 1.02E-03 | -4.76E-05 | 2.85E-06 | -6.01E-08 |
| 13 | -43.409 | 9.43E-04 | -1.1E-04 | 5.73E-06 | -9.4E-08 |
| 15 | -1.903 | -1.07E-05 | 1.04E-06 | -3.09E-08 | -6.11E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 13.8 mm behind the last surface | 0.38 |  | 0.0076 | printed | Embodiment 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 13.8 mm behind the last surface | 0.69 |  | 0.0138 | printed | Embodiment 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 13.8 mm behind the last surface | 1.24 |  | 0.0248 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the half field for the two ends only. The picture is upright because prisms turn
  it; the table lists them as plain blocks of glass, so its own picture is upside down.
- The light leaves with -0.9, -0.9, -0.9 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
