# Wide-angle lens, 6 elements, 2.66 mm, f/2.05

- lens: US8456763B2/example-1
- source: US8456763B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2.05
- half_field_deg: 65.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging optical lens assembly". It
has 6 elements. The focal length is 2.66 mm at f/2.05, with a half field of 65.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 65.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.235300 | 0.8 | 1.772 / 49.6 | element 1 |
| 2 | 3.639000 | 2.52 | air |  |
| 3 | 8.036100 | 0.75 | 1.806 / 40.9 | element 2 |
| 4 | 3.638400 | 0.934 | air |  |
| 5 | 10.385700 | 3.27 | 1.847 / 23.8 | element 3 |
| 6 | -47.846500 | 2.59 | air |  |
| 7 | -22.663400 | 1.61 | 1.620 / 60.3 | element 4 |
| 8 | -5.215600 | 0.1 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.483200 | 3.16 | 1.697 / 55.5 | element 5 |
| 11 | -3.462500 | 0.01 | air |  |
| 12 | -3.460400 | 0.81 | 1.847 / 23.8 | element 6 |
| 13 | -14.060200 | 2 | air |  |
| 14 | infinity | 0.15 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 17 | infinity | 2.38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
