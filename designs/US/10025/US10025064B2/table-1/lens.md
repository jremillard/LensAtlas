# Miniature camera lens, 7 elements, 5.7 mm, f/1.9

- lens: US10025064B2/table-1
- source: US10025064B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 1.9
- half_field_deg: 27.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by RICOH COMPANY, LTD. from the patent "Optical imaging system, camera, and
in-vehicle camera". It has 7 elements. The focal length is 5.7 mm at f/1.9, with a half field of
27.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 27.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.630 | 1.97 | 1.7234 / 38.0 | element 1 |
| 2 | 37.627 | 0.1 | air |  |
| 3 | 5.730 | 1.81 | 1.7292 / 54.7 | element 2 |
| 4 | 2.128 | 1.31 | air |  |
| 5 | 12.540 | 2.4 | 1.8503 / 32.3 | element 3 |
| 6 | 194.620 | 0.1 | air |  |
| 7 | infinity | 0.3 | air |  |
| 8 | -8.575 | 0.7 | 1.8081 / 22.8 | element 4 |
| 9 | 7.971 | 2.38 | 1.5952 / 67.7 | element 5 |
| 10 | -3.900 | 0.1 | air |  |
| 11 | -18.640 | 1.05 | 1.8040 / 46.6 | element 6 |
| 12 | -7.350 | 0.1 | air |  |
| 13 | 10.452 | 1.19 | 1.7200 / 50.2 | element 7 |
| 14 | 42.934 | 5.53 | air |  |
| 15 | infinity | 0.4 | 1.5163 / 64.1 | filter or cover glass |
| 16 | infinity | 0.15 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.0228 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
