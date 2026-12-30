# Wide-angle lens, 6 elements, 1.49 mm, f/2.05

- lens: US8456763B2/example-2
- source: US8456763B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.49
- f_number: 2.05
- half_field_deg: 90.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging optical lens assembly". It
has 6 elements. The focal length is 1.49 mm at f/2.05, with a half field of 90.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 90.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.642857 | 0.9 | 1.729 / 54.5 | element 1 |
| 2 | 3.475605 | 2.665 | air |  |
| 3 | 57.741676 | 0.8 | 1.804 / 46.6 | element 2 |
| 4 | 4.872857 | 0.686 | air |  |
| 5 | 16.295967 | 4.5 | 1.847 / 23.8 | element 3 |
| 6 | -16.295967 | 5.587 | air |  |
| 7 | 15.396205 | 1.212 | 1.619 / 60.3 | element 4 |
| 8 | -8.830435 | -0.064 | air |  |
| 9 | infinity | 0.247 | air | stop |
| 10 | 5.586419 | 3.04 | 1.729 / 54.5 | element 5 |
| 11 | -3.086420 | 0.01 | air |  |
| 12 | -3.086420 | 2.105 | 1.847 / 23.8 | element 6 |
| 13 | -28.881458 | 0.5 | air |  |
| 14 | infinity | 0.15 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 17 | infinity | 1.358 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.49 | mm | 0.0141 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
