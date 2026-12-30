# Zoom viewfinder, angular magnification 0.401 to 0.603

- lens: US6310732B1/example-1
- source: US6310732B1
- example: Table 1 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27 to 18.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder: the eye looks through it and sees the scene 0.401 to 0.603 times as large as
without it. The patent's title is "Simple power-variable finder".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 |
|---|---|---|---|---|
| 1 | 0.401 | 27 | 32.542 | 1.096 |
| 2 | 0.504 | 22 | 26.638 | 7 |
| 3 | 0.603 | 18.85 | 21.747 | 11.891 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.19 | 1.2 | 1.49023 / 57.6 | element 1 |
| 2 | 6.534 | d2 | air | asphere |
| 3 | 76.2 | 6 | 1.49023 / 57.6 | element 2 |
| 4 | -15.072 | d4 | air | asphere |
| 5 | -23.492 | 1 | 1.49023 / 57.6 | element 3, asphere |
| 6 | 244.963 | 15 | air |  |
| 7 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.447129 | 2.8093E-04 | -1.5649E-05 | 3.286E-07 | -2.68E-09 |
| 4 | 0.523188 | 6.9545E-05 | -3.8021E-07 | 4.9146E-09 | -6.5106E-12 |
| 5 | -8.445749 | -1.8854E-04 | 2.3858E-05 | -1.4844E-06 | 3.0326E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.401 |  | 0.0081 | printed | Table 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.504 |  | 0.0077 | printed | Table 1 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.603 |  | 0.015 | printed | Table 1 in text.md |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | 1.234 | 1/m | 0.06 | printed | Table 1 in text.md |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | 0.824 | 1/m | 0.06 | printed | Table 1 in text.md |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 1.475 | 1/m | 0.06 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light leaves with a convergence of -1.47 to -0.82 dioptres (1/m; negative: as from an object
  in front of the eye). One wrong radius would change that by much more, so it checks the whole
  table.
- Real rays through a pupil of 2 mm diameter leave within 0.33 dioptres of that.
- The table was read by an AI from the text of the patent and traced before it was taken.
