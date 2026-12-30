# Zoom viewfinder, angular magnification 0.50001 to 1.9125

- lens: US5900988A/table-2
- source: US5900988A
- example: Table 2 in text.md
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

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.50001 to
1.9125 times as large as without it. The patent's title is "Viewfinder having a high magnification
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
| 1 | 0.50001 | 27.35 | 23.7974 | 0.70258 |
| 2 | 0.97789 | not given | 9.21969 | 8.15636 |
| 3 | 1.9125 | 6.65 | 1.76591 | 22.73409 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.8295 | 1.2 | 1.5711 / 33.59 | element 1 |
| 2 | 19.2811 | d2 | air | asphere |
| 3 | 32.2991 | 2.4 | 1.4915 / 57.82 | element 2, asphere |
| 4 | -57.9669 | 1.5 | air |  |
| 5 | 29.5942 | 3.7 | 1.4915 / 57.82 | element 3 |
| 6 | -15.6653 | d6 | air |  |
| 7 | 88.5354 | 1.2 | 1.583 / 29.9 | element 4 |
| 8 | 17.6118 | 25 | air |  |
| 9 | 17.2135 | 3.6 | 1.4915 / 57.82 | element 5, asphere |
| 10 | -46.6694 | 6.7 | air |  |
| 11 | infinity | 1 | 1.52216 / 58.8 | glass plate or prism |
| 12 | infinity | 22 | air |  |
| 13 | 18.89 | 3.4 | 1.4915 / 57.82 | element 6, asphere |
| 14 | -30 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 2 | -4.5406 | -5.4929E-07 | 1.2595E-08 | 1.5513E-17 |
| 3 | -36.388 | -2.7109E-06 | 6.4308E-08 | -9.433E-10 |
| 9 | -2.3 | 0 | 0 | 0 |
| 13 | -2.03 | 0 | -5E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.50001 |  | 0.01 | printed | Table 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.97789 |  | 0.0196 | printed | Table 2 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.9125 |  | 0.0382 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints -5.4929 x 10^-6 for C6 of surface 2. With 10^-7, as in the nearly equal table 1,
  the light to the edge of the field stays at -1 dioptre as on the axis (within 1); with 10^-6 it is
  off by up to 15 dioptres.
- The patent uses kappa = K + 1.
- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
