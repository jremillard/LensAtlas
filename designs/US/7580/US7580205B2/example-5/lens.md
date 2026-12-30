# Camera lens, 6 elements, 1.8 mm, f/2

- lens: US7580205B2/example-5
- source: US7580205B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 2
- half_field_deg: 85.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging device". It has 6
elements. The focal length is 1.8 mm at f/2, with a half field of 85.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 85.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.99 | 1.55 | 1.8348 / 42.7 | element 1 |
| 2 | 3.51 | 2.16 | air |  |
| 3 | infinity | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 2.80 | 0.89 | air |  |
| 5 | 17.17 | 2.66 | 1.8467 / 23.8 | element 3 |
| 6 | -6.66 | 1.55 | air |  |
| 7 | infinity | 0.34 | air | stop |
| 8 | 28.69 | 3 | 1.7550 / 52.3 | element 4 |
| 9 | -5.15 | 0.23 | air |  |
| 10 | 6.54 | 2.88 | 1.5831 / 59.4 | element 5 |
| 11 | -2.90 | 1.09 | 1.9229 / 18.9 | element 6 |
| 12 | -11.34 | 2.25 | air |  |
| 13 | infinity | 0.4 | 1.5168 / 64.2 | filter or cover glass |
| 14 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.0661 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
