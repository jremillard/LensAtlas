# Viewfinder, 9 elements, angular magnification 0.2 to 1.19

- lens: US5055868A/example-5
- source: US5055868A
- example: Numerical Example 5 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.8 to 2.45
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Variable magnification finder of real image
type". It has 9 elements with spherical surfaces only. The angular magnification is 0.2 to 1.19. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 0.2 | 27.8 | 51.29 | 12.88 | 23.5 |
| 2 | 0.46 | 12.65 | 27.7 | 23.54 | 23.5 |
| 3 | 1.19 | 2.45 | 16.18 | 53.88 | 23.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.02 | 4 | 1.6968 / 55.5 | element 1 |
| 2 | -10.16 | 0.3 | air |  |
| 3 | 21.02 | 4 | 1.48749 / 70.2 | element 2 |
| 4 | -17.92 | 12.21 | air |  |
| 5 | 12.93 | 4 | 1.50137 / 56.4 | element 3 |
| 6 | 98.42 | d6 | air |  |
| 7 | 20.64 | 3 | 1.51633 / 64.1 | element 4 |
| 8 | -26.74 | 0.2 | air |  |
| 9 | 9.64 | 3 | 1.51633 / 64.1 | element 5 |
| 10 | -267.23 | 2.28 | air |  |
| 11 | -14.49 | 2 | 1.80518 / 25.4 | element 6 |
| 12 | 9.64 | 2.48 | air |  |
| 13 | 67.21 | 3 | 1.71299 / 53.8 | element 7 |
| 14 | -11.21 | d14 | air |  |
| 15 | 18 | 3 | 1.50137 / 56.4 | element 8 |
| 16 | infinity | d16 | air |  |
| 17 | 34.96 | 3 | 1.71299 / 53.8 | element 9 |
| 18 | -35.06 | 16 | air |  |
| 19 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.2 |  | 0.006 | printed | Numerical Example 5 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.46 |  | 0.006 | printed | Numerical Example 5 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.19 |  | 0.0071 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The smallest full field is printed twice as 4.9 degrees. The magnifications ask for about 10
  degrees at that position, as in the other examples (20.1 and 14.3 degrees at about 1), so 9.9 may
  be meant; the printed value is kept.
- The table calls the first space D4. It is the variable space D6.
- The eyepiece has the eye 16 or 17 mm behind it (last row).
- With the printed numbers the light leaves with -1.1, -1, -0.68 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
