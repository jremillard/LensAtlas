# Zoom viewfinder, angular magnification 0.43598 to 1.964

- lens: US5900988A/table-5
- source: US5900988A
- example: Table 5 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.3 to 5.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation: the eye looks through it and sees the scene 0.43598 to 1.964
times as large as without it. The patent's title is "Viewfinder having a high magnification ratio".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 7.9 mm for
  drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | half field (deg) | d2 | d6 |
|---|---|---|---|---|
| 1 | 0.43598 | 27.3 | 24.9431 | 0.70446 |
| 2 | 0.92595 | not given | 8.69553 | 8.34664 |
| 3 | 1.964 | 5.65 | 1.0541 | 24.53769 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.4556 | 1.1 | 1.583 / 29.9 | element 1 |
| 2 | 18.5186 | d2 | air | asphere |
| 3 | 29.1277 | 1.6 | 1.4908 / 57.07 | element 2, asphere |
| 4 | 123.5455 | 1.2 | air |  |
| 5 | 22.6741 | 3.8 | 1.4908 / 57.07 | element 3 |
| 6 | -12.2231 | d6 | air |  |
| 7 | 68.0259 | 1.1 | 1.583 / 29.9 | element 4 |
| 8 | 15.9371 | 24 | air |  |
| 9 | 16.8781 | 3 | 1.4908 / 57.07 | element 5, asphere |
| 10 | -35.1 | 6.2 | air |  |
| 11 | infinity | 1.2 | 1.52216 / 58.8 | glass plate or prism |
| 12 | infinity | 22 | air |  |
| 13 | 18.9 | 3.4 | 1.4908 / 57.07 | element 6, asphere |
| 14 | -30.32 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.0492 | 0 | 0 | -8.3912E-10 | 0 | 0 | 0 |
| 3 | -91 | 1.9494E-04 | -1.9184E-05 | 6.6542E-07 | -1.416E-08 | 5E-11 | 2E-12 |
| 9 | -4 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -2 | 0 | 0 | -5E-10 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.43598 |  | 0.0087 | printed | Table 5 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.92595 |  | 0.0185 | printed | Table 5 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye 15 mm behind the last surface | 1.964 |  | 0.0393 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 1.4160 x 10^-8 for C10 of surface 3. With a minus sign, as in tables 3, 6 and 7,
  the light to the edge of the field stays at -1 dioptre (within 1); with the printed sign it is off
  by many dioptres at the largest magnification.
- The patent uses kappa = K + 1.
- The light leaves with -1.0, -1.0, -1.0 dioptres (1/m; negative: as from an object in front of the
  eye) at the three positions. One wrong radius would change that by much more, so it checks the
  whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
