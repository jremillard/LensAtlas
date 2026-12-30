# Zoom lens, 10 elements, 36.19 to 130.51 mm, f/3.6 to 8.1

- lens: US5289317A/example-15
- source: US5289317A
- example: Example 15, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.19 to 130.51
- f_number: 3.6 to 8.1
- half_field_deg: 30.85 to 9.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.19 to 130.51 mm at f/3.6 to 8.1, with a half field
of 30.85 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.19 | 3.6 | 30.85 | 24.22 | 12.19 | 11.04051 |
| 2 | 75.56 | not given | not given | 9.65 | 3.24 | 42.87406 |
| 3 | 130.51 | 8.1 | 9.4 | 0.98 | 0.48 | 79.97633 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.6 | 1.75 | 1.7725 / 49.6 |  |
| 2 | 26.42 | 2.35 | air |  |
| 3 | 28.26 | 5.33 | 1.58347 / 29.8 |  |
| 4 | -2878.99 | d4 | air |  |
| 5 | 40.19 | 2.73 | 1.51633 / 64.1 |  |
| 6 | -160.34 | 0.2 | air |  |
| 7 | 29.79 | 4.68 | 1.57135 / 53 |  |
| 8 | -27.74 | 1.19 | 1.84666 / 23.9 |  |
| 9 | -737.02 | 7.54 | air |  |
| 10 | infinity | 1.15 | air | stop |
| 11 | 77.19 | 1.33 | 1.834 / 37.2 |  |
| 12 | 24.48 | 0.67 | air |  |
| 13 | 41.72 | 2.55 | 1.68893 / 31.1 |  |
| 14 | -49.37 | d14 | air |  |
| 15 | 38.93 | 3.5 | 1.59551 / 39.2 |  |
| 16 | -42.87 | 0.19 | air |  |
| 17 | 185.98 | 1.3 | 1.834 / 37.2 |  |
| 18 | 27.46 | 5.62 | air |  |
| 19 | -14.34 | 1.5 | 1.62299 / 58.1 |  |
| 20 | -61.83 | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.19 | mm | 0.145 | printed | table |
| f_2 | focal length | position 2 | 75.56 | mm | 0.302 | printed | table |
| f_3 | focal length | position 3 | 130.51 | mm | 0.522 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the F-number as "1:36" without its decimal point; it is read as 3.6, as in the
  neighboring examples.
- Misprint corrected: thickness 16 is printed 0.10. With it the focal lengths are 1.1, 2.3 and 3.8
  percent too long. With 0.19 all three come out within 0.08 percent, and so does the ratio of the
  focal lengths of groups 3 and 2 in table 2 (1.205).
- The table was read by an AI from the text of the patent and traced before it was taken.
