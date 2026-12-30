# Camera lens, 6 elements, 6.1 mm, f/1.6

- lens: US11550124B2/table-4
- source: US11550124B2
- example: Table 3, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 1.6
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Camera lens including six
lenses of −++−++ refractive powers, camera module and vehicle". It has 6 elements. The focal length
is 6.1 mm at f/1.6, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.625 | 1 | 1.57 / 56.1 | element 1 |
| 2 | 5.070 | 2 | air |  |
| 3 | 26.677 | 1.57 | 1.90 / 31.3 | element 2 |
| 4 | -10.897 | 0.1 | air |  |
| 5 | 5.589 | 2 | 1.85 / 30.1 | element 3 |
| 6 | 5.926 | 1.15 | air |  |
| 7 | -15.432 | 0.5 | 1.92 / 20.9 | element 4 |
| 8 | 5.667 | 2.83 | 1.59 / 67.3 | element 5 |
| 9 | -5.242 | 0.1 | air |  |
| 10 | 9.695 | 3.38 | 1.85 / 32.3 | element 6 |
| 11 | 77.028 | 0.7 | air |  |
| 12 | infinity | 0.55 | 1.517 / 64.21 | filter or cover glass |
| 13 | infinity | 3.62 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.21 | filter or cover glass |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.0245 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (6.142 mm) can differ a little from the printed one.
