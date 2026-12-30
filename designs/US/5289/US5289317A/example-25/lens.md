# Zoom lens, 11 elements, 34.3 to 139.26 mm, f/3.5 to 9

- lens: US5289317A/example-25
- source: US5289317A
- example: Example 25, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.3 to 139.26
- f_number: 3.5 to 9
- half_field_deg: 32.2 to 8.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 34.3 to 139.26 mm at f/3.5 to 9, with a half field of
32.2 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 34.3 | 3.5 | 32.2 | 25.75 | 10.57 | 10.98 |
| 2 | 79.45 | not given | not given | 7.47 | 5.32 | 42.41 |
| 3 | 139.26 | 9 | 8.8 | 1.03 | 2.92 | 82.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -95.76 | 1.5 | 1.883 / 40.8 |  |
| 2 | 28.21 | 2 | air |  |
| 3 | 30.66 | 4 | 1.75604 / 25 |  |
| 4 | 174.67 | d4 | air |  |
| 5 | 2510.44 | 2.73 | 1.497 / 81.6 |  |
| 6 | -43.69 | 0.16 | air |  |
| 7 | 34.42 | 3.21 | 1.51742 / 52.4 |  |
| 8 | -46.88 | 1.07 | 1.84666 / 23.9 |  |
| 9 | 1364.49 | 0.16 | air |  |
| 10 | 14.79 | 3.78 | 1.617 / 62.8 |  |
| 11 | 53.52 | 1.98 | air |  |
| 12 | infinity | 0.72 | air | stop |
| 13 | -169.23 | 3.11 | 1.834 / 37.2 |  |
| 14 | 14.37 | 0.92 | air |  |
| 15 | 24.83 | 2.73 | 1.62045 / 38.1 |  |
| 16 | -37 | d16 | air |  |
| 17 | -62.25 | 3 | 1.5927 / 35.3 |  |
| 18 | -18.34 | 2.45 | air |  |
| 19 | -17.86 | 1.2 | 1.72916 / 54.7 |  |
| 20 | -75.25 | 4.45 | air |  |
| 21 | -14.46 | 1.2 | 1.48749 / 70.2 |  |
| 22 | -31.06 | d22 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.3 | mm | 0.137 | printed | table |
| f_2 | focal length | position 2 | 79.45 | mm | 0.318 | printed | table |
| f_3 | focal length | position 3 | 139.26 | mm | 0.557 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: space 11 is printed 1.62. With it the focal lengths are 4, 7 and 11 percent
  too long and the rays do not come together. With 1.98 the focal lengths are right within 0.2
  percent and the back distances are 10.96, 42.4 and 82.3 (printed 10.98, 42.41 and 82.21). The
  numbers only prove that the space around the stop, 11 and 12 together, is 0.36 too short; space 12
  is 0.72 in example 24 as well, so space 11 was changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
