# Zoom viewfinder, angular magnification 0.38 to 1.22

- lens: US5748381A/embodiment-4
- source: US5748381A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.6 to 7.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Ricoh Company, Ltd.: the eye looks through it and sees the scene 0.38 to 1.22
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
| 1 | 0.38 | 24.6 | 2.49 | 8.85 | 1.88 | 1.58 |
| 2 | 0.68 | not given | 6.55 | 4.79 | 0.3 | 3.16 |
| 3 | 1.22 | 7.8 | 10.84 | 0.5 | 2.41 | 1.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.373 | 2.08 | 1.492 / 58 | element 1 |
| 2 | -12.18 | d2 | air | asphere |
| 3 | -5.879 | 1.2 | 1.492 / 58 | element 2, asphere |
| 4 | 8.123 | d4 | air |  |
| 5 | 9.167 | 2.36 | 1.492 / 58 | element 3 |
| 6 | -20.538 | d6 | air |  |
| 7 | 9.039 | 1.55 | 1.492 / 58 | element 4 |
| 8 | 36.232 | d8 | air | asphere |
| 9 | infinity | 16.4 | 1.526 / 52 | prism |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 1.4 | 1.517 / 64 | liquid crystal display plate |
| 12 | infinity | 0.25 | air |  |
| 13 | 9.051 | 35 | 1.492 / 58 | prism, asphere |
| 14 | infinity | 0.3 | air |  |
| 15 | 12.363 | 2 | 1.585 / 28 | element 5 |
| 16 | 7.358 | 0.5 | air |  |
| 17 | 7.906 | 1.63 | 1.492 / 58 | element 6, asphere |
| 18 | -63.873 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.51 | 2.52E-05 | 1.15E-05 | -4.45E-07 | 6.87E-09 |
| 3 | -8.162 | -2.32E-03 | 2.9E-04 | -1.52E-05 | 3.67E-07 |
| 8 | 48.79 | 1.05E-03 | -5.19E-05 | 3.09E-06 | -6.03E-08 |
| 13 | -41.338 | 1.41E-03 | -1.2E-04 | 4.98E-06 | -6.97E-08 |
| 17 | -0.658 | 1.1E-04 | 3.44E-06 | -1.07E-07 | 4.64E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 13 mm behind the last surface | 0.38 |  | 0.0076 | printed | Embodiment 4 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 13 mm behind the last surface | 0.68 |  | 0.0136 | printed | Embodiment 4 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 13 mm behind the last surface | 1.22 |  | 0.0244 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the half field for the two ends only. The picture is upright because prisms turn
  it; the table lists them as plain blocks of glass, so its own picture is upside down.
- In the table the last distance (13.0) is labelled r18. It is d18, the distance to the eye.
- The light leaves with -0.2, -0.2, -0.2 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
