# Zoom viewfinder, angular magnification 0.37 to 1.2

- lens: US5748381A/embodiment-1
- source: US5748381A
- example: Embodiment 1 in text.md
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

A zoom viewfinder by Ricoh Company, Ltd.: the eye looks through it and sees the scene 0.37 to 1.2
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.8 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 0.37 | 24.1 | 2.52 | 8.76 | 1.92 | 1.18 |
| 2 | 0.67 | not given | 6.57 | 4.71 | 0.3 | 2.8 |
| 3 | 1.2 | 8.2 | 10.78 | 0.5 | 1.92 | 1.18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 398.09 | 2.12 | 1.492 / 58 | element 1 |
| 2 | -10.85 | d2 | air | asphere |
| 3 | -5.78 | 1.2 | 1.492 / 58 | element 2, asphere |
| 4 | 8.09 | d4 | air |  |
| 5 | 9.09 | 2.61 | 1.492 / 58 | element 3 |
| 6 | -22.64 | d6 | air |  |
| 7 | 8.38 | 1.7 | 1.492 / 58 | element 4 |
| 8 | 34.21 | d8 | air | asphere |
| 9 | infinity | 16.4 | 1.526 / 52 | prism |
| 10 | infinity | 0.95 | air |  |
| 11 | 9.73 | 35 | 1.492 / 58 | prism, asphere |
| 12 | infinity | 0.3 | air |  |
| 13 | 13.42 | 2 | 1.492 / 58 | element 5, asphere |
| 14 | -125.81 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.491 | 3.4E-06 | 1.42E-05 | -4.27E-07 | 4.42E-09 |
| 3 | -7.412 | -2.01E-03 | 2.54E-04 | -1.1E-05 | 1.93E-07 |
| 8 | 49.517 | 1.04E-03 | -5.04E-05 | 3.06E-06 | -6.83E-08 |
| 11 | -72.338 | 1.44E-03 | -1.03E-04 | 3.3E-06 | -2.83E-08 |
| 13 | -1.85 | -1.78E-05 | 2.03E-06 | -9.45E-08 | 1.08E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 13.4 mm behind the last surface | 0.37 |  | 0.0074 | printed | Embodiment 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 13.4 mm behind the last surface | 0.67 |  | 0.0134 | printed | Embodiment 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 13.4 mm behind the last surface | 1.2 |  | 0.024 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the half field for the two ends only. The picture is upright because prisms turn
  it; the table lists them as plain blocks of glass, so its own picture is upside down.
- The light leaves with -1.0, -0.9, -0.9 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
