# Camera lens, 11 elements, 25.01 mm, f/1.6

- lens: US11994745B2/table-4
- source: US11994745B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.01
- f_number: 1.6
- half_field_deg: 18.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Optical system and imaging device". It has 11
elements with spherical surfaces only. The focal length is 25.01 mm at f/1.6, with a half field of
18.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.554 | 1.2 | 1.801 / 34.97 | element 1 |
| 2 | 27.045 | 9.108 | air |  |
| 3 | 46.478 | 6.975 | 1.72 / 46.02 | element 2 |
| 4 | -39.323 | 4.43 | air |  |
| 5 | 25.549 | 2.901 | 1.859 / 22.73 | element 3 |
| 6 | 39.096 | 0.732 | air |  |
| 7 | 20.221 | 6.593 | 1.497 / 81.54 | element 4 |
| 8 | -46.742 | 1 | 1.6134 / 44.27 | element 5 |
| 9 | 13.281 | 4.92 | air |  |
| 10 | infinity | 5.989 | air | stop |
| 11 | -14.797 | 1 | 1.8548 / 24.8 | element 6 |
| 12 | 43.598 | 4.863 | 1.497 / 81.54 | element 7 |
| 13 | -16.653 | 0.15 | air |  |
| 14 | 45.138 | 4.288 | 1.9053 / 35.04 | element 8 |
| 15 | -31.266 | 0.3 | air |  |
| 16 | 18.547 | 6.064 | 1.4388 / 94.94 | element 9 |
| 17 | -18.547 | 1 | 1.5174 / 52.2 | element 10 |
| 18 | 13.996 | 3.957 | air |  |
| 19 | 36.605 | 2.743 | 1.744 / 44.79 | element 11 |
| 20 | 235.499 | 14.814 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.01 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
