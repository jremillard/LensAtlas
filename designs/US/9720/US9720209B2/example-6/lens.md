# Camera lens, 9 elements, 8.119 mm, f/1.83

- lens: US9720209B2/example-6
- source: US9720209B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.119
- f_number: 1.83
- half_field_deg: 26.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements. The focal length is 8.119 mm at f/1.83, with a half field of 26.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Half field: 26.2 degrees.
- Image: surface 21, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.69961 | 3.701 | 1.51633 / 64.14 | element 1 |
| 2 | -691.64231 | 0.785 | air |  |
| 3 | 12.46968 | 2.95 | 1.77250 / 49.60 | element 2 |
| 4 | 6.16213 | 3.106 | air |  |
| 5 | infinity | 2.206 | 1.51742 / 52.43 | element 3 |
| 6 | -19.81483 | 0.82 | air |  |
| 7 | -10.37194 | 0.9 | 1.52249 / 59.83 | element 4 |
| 8 | 7.86724 | 3.108 | air |  |
| 9 | 14.34888 | 4.35 | 1.80100 / 34.97 | element 5 |
| 10 | -24.17972 | 2.309 | air |  |
| 11 | infinity | 2.01 | air | stop |
| 12 | -218.56585 | 0.7 | 1.92286 / 18.90 | element 6 |
| 13 | 13.93691 | 0.45 | air |  |
| 14 | 74.04006 | 2.6 | 1.71299 / 53.87 | element 7 |
| 15 | -13.09259 | 0.1 | air |  |
| 16 | 11.82093 | 0.71 | 1.74950 / 35.28 | element 8 |
| 17 | 7.82369 | 5.268 | 1.71299 / 53.87 | element 9 |
| 18 | -35.86550 | 2 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | 7.338399 | air |  |
| 21 | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.119 | mm | 0.0325 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 7.55 for the last distance. There the rays do not meet: they come together 7.3384
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
