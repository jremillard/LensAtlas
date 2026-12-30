# Zoom viewfinder, angular magnification 0.5002 to 1.91324

- lens: US5900988A/table-3
- source: US5900988A
- example: Table 3 in text.md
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

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.5002 to
1.91324 times as large as without it. The patent's title is "Viewfinder having a high magnification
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
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 7.7 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.5002 | 27.35 | 22.29995 | 0.67775 |
| 2 | 0.97826 | not given | 8.59691 | 7.6843 |
| 3 | 1.91324 | 6.65 | 1.59035 | 21.38737 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.6233 | 1.1 | 1.5711 / 33.59 | element 1 |
| 2 | 18.0779 | d2 | air | asphere |
| 3 | 32.7749 | 2.2 | 1.4915 / 57.82 | element 2, asphere |
| 4 | -55.877 | 1.4 | air |  |
| 5 | 27.1311 | 3.6 | 1.4915 / 57.82 | element 3 |
| 6 | -14.3316 | d6 | air |  |
| 7 | 82.4246 | 1.1 | 1.583 / 29.9 | element 4 |
| 8 | 16.6262 | 23.6 | air |  |
| 9 | 16.0172 | 3.4 | 1.4915 / 57.82 | element 5, asphere |
| 10 | -45.4312 | 6.2 | air |  |
| 11 | infinity | 1 | 1.52216 / 58.8 | glass plate or prism |
| 12 | infinity | 13.3 | air |  |
| 13 | infinity | 9 | 1.5711 / 33.59 | glass plate or prism |
| 14 | 46.6 | 1 | air |  |
| 15 | 14.75 | 3.4 | 1.4915 / 57.82 | element 6, asphere |
| 16 | -20.9 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 2 | -4.7375 | -2.0648E-07 | 2.8415E-09 | 2.7074E-17 |
| 3 | -48.462 | -3.9088E-06 | 8.4948E-08 | -1.2156E-09 |
| 9 | -2.2 | 0 | 0 | 0 |
| 15 | -2.19 | -6.3E-07 | 1.4E-08 | -1.24E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.5002 |  | 0.01 | printed | Table 3 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.97826 |  | 0.0196 | printed | Table 3 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.91324 |  | 0.0383 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses kappa = K + 1.
- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
