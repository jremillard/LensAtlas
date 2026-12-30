# Viewfinder, 8 elements, angular magnification 0.36 to 2.07

- lens: US5055868A/example-6
- source: US5055868A
- example: Numerical Example 6 in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.8 to 2.45
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Variable magnification finder of real image
type". It has 8 elements with spherical surfaces only. The angular magnification is 0.36 to 2.07.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d6 | d14 |
|---|---|---|---|---|
| 1 | 0.36 | 27.8 | 51.29 | 28.77 |
| 2 | 0.8 | 12.65 | 27.7 | 39.43 |
| 3 | 2.07 | 2.45 | 16.18 | 69.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.08 | 4 | 1.6968 / 55.5 | element 1 |
| 2 | -10.16 | 0.3 | air |  |
| 3 | 21.02 | 4 | 1.48749 / 70.2 | element 2 |
| 4 | -17.92 | 12.2 | air |  |
| 5 | 12.98 | 4 | 1.50137 / 56.4 | element 3 |
| 6 | 98.42 | d6 | air |  |
| 7 | 20.64 | 3 | 1.51633 / 64.1 | element 4 |
| 8 | -26.74 | 0.2 | air |  |
| 9 | 9.64 | 3 | 1.51633 / 64.1 | element 5 |
| 10 | -267.23 | 2.28 | air |  |
| 11 | -14.49 | 2 | 1.80518 / 25.4 | element 6 |
| 12 | 9.64 | 2.48 | air |  |
| 13 | 67.21 | 3 | 1.71299 / 53.8 | element 7 |
| 14 | -11.21 | d14 | air |  |
| 15 | 15 | 3 | 1.49171 / 57.4 | element 8 |
| 16 | -13.55 | 16 | air |  |
| 17 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.36 |  | 0.006 | printed | Numerical Example 6 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.8 |  | 0.006 | printed | Numerical Example 6 in text.md |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 2.07 |  | 0.0124 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The smallest full field is printed twice as 4.9 degrees. The magnifications ask for about 10
  degrees at that position, as in the other examples (20.1 and 14.3 degrees at about 1), so 9.9 may
  be meant; the printed value is kept.
- The table calls the first space D4. It is the variable space D6.
- The eyepiece has the eye 16 or 17 mm behind it (last row).
- With the printed numbers the light leaves with -0.92, -0.75, 0.43 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
