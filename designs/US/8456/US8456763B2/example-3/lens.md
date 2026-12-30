# Wide-angle lens, 6 elements, 1.32 mm, f/2.05

- lens: US8456763B2/example-3
- source: US8456763B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.32
- f_number: 2.05
- half_field_deg: 90.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging optical lens assembly". It
has 6 elements. The focal length is 1.32 mm at f/2.05, with a half field of 90.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 90.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.327100 | 1 | 1.729 / 54.5 | element 1 |
| 2 | 5.059800 | 4.46 | air |  |
| 3 | -13.527200 | 1.7 | 1.729 / 54.5 | element 2 |
| 4 | 7.122100 | 3.34 | air |  |
| 5 | -35.616800 | 1.53 | 1.847 / 23.8 | element 3 |
| 6 | -10.692600 | 13.46 | air |  |
| 7 | infinity | 1.18 | air | stop |
| 8 | 11.920500 | 0.99 | 1.517 / 64.2 | element 4 |
| 9 | -49.761100 | 0.22 | air |  |
| 10 | 8.001800 | 2.73 | 1.620 / 60.3 | element 5 |
| 11 | -3.359700 | 0.01 | air |  |
| 12 | -3.357900 | 1.23 | 1.847 / 23.8 | element 6 |
| 13 | -7.482900 | 1.5 | air |  |
| 14 | infinity | 0.55 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 17 | infinity | 3.292 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.32 | mm | 0.00631 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
