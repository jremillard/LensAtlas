# Viewfinder, 11 elements, angular magnification 0.423 to 1.14

- lens: US5055868A/example-1
- source: US5055868A
- example: Numerical Example 1 in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 27.7 to 10.05
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Variable magnification finder of real image
type". It has 11 elements with spherical surfaces only. The angular magnification is 0.423 to 1.14.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d6 | d16 |
|---|---|---|---|---|
| 1 | 0.423 | 27.7 | 29.936 | 18.038 |
| 2 | 1.143 | 10.05 | 18.186 | 52.037 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.23 | 5.81 | 1.51633 / 64.1 | element 1 |
| 2 | -9.648 | 1.86 | air |  |
| 3 | 14.432 | 3.51 | 1.51633 / 64.1 | element 2 |
| 4 | 29.228 | 6.85 | air |  |
| 5 | 12.737 | 3.98 | 1.7725 / 49.6 | element 3 |
| 6 | 21.439 | d6 | air |  |
| 7 | 15.692 | 2.5 | 1.60311 / 60.7 | element 4 |
| 8 | -18.888 | 0.2 | air |  |
| 9 | 8.254 | 3 | 1.60311 / 60.7 | element 5 |
| 10 | 12.454 | 2.95 | air |  |
| 11 | -11.28 | 2 | 1.84666 / 23.9 | element 6 |
| 12 | 8.309 | 1.4 | air |  |
| 13 | -16.69 | 3 | 1.713 / 53.8 | element 7 |
| 14 | -10.741 | 0.2 | air |  |
| 15 | 18.715 | 4 | 1.48749 / 70.2 | element 8 |
| 16 | -13.247 | d16 | air |  |
| 17 | -107.395 | 2.65 | 1.50137 / 56.4 | element 9 |
| 18 | -18 | 27.1 | air |  |
| 19 | 200 | 2.5 | 1.48171 / 57.4 | element 10 |
| 20 | -34 | 0.3 | air |  |
| 21 | 34 | 2.5 | 1.49171 / 57.4 | element 11 |
| 22 | -200 | 17 | air |  |
| 23 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.423 |  | 0.006 | printed | Numerical Example 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 1.143 |  | 0.0069 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the second magnification as 11.43 and the angles as 55.4 to 70.1 in the heading;
  1.143 and 20.1 degrees (table of spaces) are meant.
- The eyepiece has the eye 16 or 17 mm behind it (last row).
- With the printed numbers the light leaves with -1.7, -1.7 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
