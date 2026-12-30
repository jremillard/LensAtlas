# Camera lens, 6 elements, 2.1 mm, f/2

- lens: US7580205B2/example-7
- source: US7580205B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2
- half_field_deg: 63.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging device". It has 6
elements. The focal length is 2.1 mm at f/2, with a half field of 63.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 63.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.73 | 2.22 | 2.0820 / 30.1 | element 1 |
| 2 | 3.40 | 2.21 | air |  |
| 3 | -10000.0 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 2.73 | 1.02 | air |  |
| 5 | 14.54 | 2.49 | 1.7999 / 29.8 | element 3 |
| 6 | -8.80 | 1.6 | air |  |
| 7 | infinity | 0.24 | air | stop |
| 8 | 23.31 | 2.86 | 1.8348 / 42.7 | element 4 |
| 9 | -5.97 | 0.17 | air |  |
| 10 | 9.29 | 2.81 | 1.7550 / 52.3 | element 5 |
| 11 | -3.17 | 1.18 | 2.1435 / 17.8 | element 6 |
| 12 | -9.39 | 2.96 | air |  |
| 13 | infinity | 0.4 | 1.5168 / 64.2 | filter or cover glass |
| 14 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0583 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
