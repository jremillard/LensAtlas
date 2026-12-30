# Wide-angle lens, 6 elements, 1.34 mm, f/2.05

- lens: US8456763B2/example-6
- source: US8456763B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: 2.05
- half_field_deg: 88.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging optical lens assembly". It
has 6 elements. The focal length is 1.34 mm at f/2.05, with a half field of 88.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 88.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.829257 | 0.9 | 1.729 / 54.5 | element 1 |
| 2 | 3.415470 | 3.004 | air |  |
| 3 | 39.011860 | 3.015 | 1.805 / 25.4 | element 2 |
| 4 | 2.721369 | 0.664 | air |  |
| 5 | 10.607716 | 3.6 | 1.847 / 23.8 | element 3 |
| 6 | -13.048816 | 0.5 | air |  |
| 7 | 8.567473 | 3.412 | 1.697 / 56.2 | element 4 |
| 8 | -5.567471 | 0 | air |  |
| 9 | infinity | 0.745 | air | stop |
| 10 | 4.533182 | 2.216 | 1.729 / 54.5 | element 5 |
| 11 | -2.033179 | 0.01 | air |  |
| 12 | -2.033179 | 0.907 | 1.847 / 23.8 | element 6 |
| 13 | 28.938535 | 0.5 | air |  |
| 14 | infinity | 0.15 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 17 | infinity | 0.746 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.0166 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
