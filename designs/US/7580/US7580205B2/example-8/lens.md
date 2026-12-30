# Camera lens, 6 elements, 1.8 mm, f/2

- lens: US7580205B2/example-8
- source: US7580205B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 2
- half_field_deg: 83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging device". It has 6
elements. The focal length is 1.8 mm at f/2, with a half field of 83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.52 | 2.17 | 1.8348 / 42.7 | element 1 |
| 2 | 3.49 | 2.18 | air |  |
| 3 | -169.95 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 2.82 | 0.87 | air |  |
| 5 | 19.13 | 2.9 | 1.8467 / 23.8 | element 3 |
| 6 | -9.65 | 1.56 | air |  |
| 7 | infinity | 0.33 | air | stop |
| 8 | 15.54 | 2.97 | 1.5831 / 59.4 | element 4 |
| 9 | -4.86 | 0.15 | air |  |
| 10 | 6.13 | 2.81 | 1.5168 / 64.2 | element 5 |
| 11 | -2.92 | 0.91 | 1.9229 / 18.9 | element 6 |
| 12 | -6.07 | 3.31 | air |  |
| 13 | infinity | 0.4 | 1.5168 / 64.2 | filter or cover glass |
| 14 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.101 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
