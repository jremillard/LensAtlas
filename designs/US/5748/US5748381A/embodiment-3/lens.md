# Zoom viewfinder, angular magnification 0.38 to 1.23

- lens: US5748381A/embodiment-3
- source: US5748381A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.6 to 8.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Ricoh Company, Ltd.: the eye looks through it and sees the scene 0.38 to 1.23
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 0.38 | 24.6 | 2.35 | 8.92 | 1.93 | 1.64 |
| 2 | 0.68 | not given | 6.44 | 4.83 | 0.3 | 3.27 |
| 3 | 1.23 | 8.3 | 10.77 | 0.5 | 2.46 | 1.11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.25 | 1.97 | 1.492 / 58 | element 1 |
| 2 | -11.37 | d2 | air | asphere |
| 3 | -5.938 | 1.2 | 1.492 / 58 | element 2, asphere |
| 4 | 8.154 | d4 | air |  |
| 5 | 9.107 | 2.44 | 1.492 / 58 | element 3 |
| 6 | -21.535 | d6 | air |  |
| 7 | 8.924 | 1.56 | 1.492 / 58 | element 4 |
| 8 | 32.993 | d8 | air | asphere |
| 9 | infinity | 16.4 | 1.526 / 52 | prism |
| 10 | infinity | 1.4 | air |  |
| 11 | 8.979 | 35 | 1.526 / 52 | prism, asphere |
| 12 | infinity | 0.3 | air |  |
| 13 | 16.309 | 2 | 1.585 / 28 | element 5 |
| 14 | 12.035 | 0.5 | air |  |
| 15 | 11.106 | 1.2 | 1.492 / 58 | element 6, asphere |
| 16 | -64.988 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.457 | 2.38E-05 | 1.23E-05 | -4.04E-07 | 5.35E-09 |
| 3 | -9.075 | -2.49E-03 | 3.01E-04 | -1.46E-05 | 3.07E-07 |
| 8 | 44.55 | 1.01E-03 | -4.93E-05 | 2.84E-06 | -5.78E-08 |
| 11 | -50.918 | 1.45E-03 | -1.2E-04 | 4.97E-06 | -7.02E-08 |
| 15 | -1.368 | 1.86E-05 | 7.52E-07 | -4.16E-08 | 1.46E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 13 mm behind the last surface | 0.38 |  | 0.0076 | printed | Embodiment 3 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 13 mm behind the last surface | 0.68 |  | 0.0136 | printed | Embodiment 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 13 mm behind the last surface | 1.23 |  | 0.0246 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the half field for the two ends only. The picture is upright because prisms turn
  it; the table lists them as plain blocks of glass, so its own picture is upside down.
- The light leaves with -1.0, -1.0, -0.9 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
