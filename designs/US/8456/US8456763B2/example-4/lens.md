# Wide-angle lens, 6 elements, 2.68 mm, f/2.05

- lens: US8456763B2/example-4
- source: US8456763B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.05
- half_field_deg: 77
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging optical lens assembly". It
has 6 elements. The focal length is 2.68 mm at f/2.05, with a half field of 77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.309734 | 0.8 | 1.772 / 49.6 | element 1 |
| 2 | 3.330613 | 2.085 | air |  |
| 3 | 6.026690 | 0.75 | 1.806 / 40.9 | element 2 |
| 4 | 3.270825 | 0.859 | air |  |
| 5 | 7.662442 | 3.782 | 1.847 / 23.8 | element 3 |
| 6 | 50.000000 | 1.222 | air |  |
| 7 | -37.872164 | 1.907 | 1.620 / 60.3 | element 4 |
| 8 | -4.613304 | 0.1 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 6.987373 | 3.225 | 1.697 / 55.5 | element 5 |
| 11 | -3.448276 | 0.01 | air |  |
| 12 | -3.448276 | 1.605 | 1.847 / 23.8 | element 6 |
| 13 | -15.703776 | 1.3 | air |  |
| 14 | infinity | 0.15 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 17 | infinity | 2.295 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
