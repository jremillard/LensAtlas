# Miniature camera lens, 7 elements, 5.51 mm, f/2.2

- lens: US10025064B2/table-4
- source: US10025064B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.51
- f_number: 2.2
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by RICOH COMPANY, LTD. from the patent "Optical imaging system, camera, and
in-vehicle camera". It has 7 elements. The focal length is 5.51 mm at f/2.2, with a half field of
28.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 28.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.041 | 1.9 | 1.6655 / 32.4 | element 1 |
| 2 | -472.010 | 1.03 | air |  |
| 3 | 5.495 | 2.23 | 1.7440 / 44.9 | element 2 |
| 4 | 2.185 | 1.33 | air |  |
| 5 | 12.444 | 2.14 | 1.7542 / 28.6 | element 3 |
| 6 | -50.000 | 0.2 | air |  |
| 7 | infinity | 0.35 | air |  |
| 8 | -5.939 | 0.87 | 1.7552 / 27.6 | element 4 |
| 9 | 6.493 | 1.91 | 1.6204 / 60.3 | element 5 |
| 10 | -3.965 | 0.2 | air |  |
| 11 | 187.746 | 1.56 | 1.6204 / 60.3 | element 6 |
| 12 | -7.226 | 0.2 | air |  |
| 13 | 10.787 | 1.37 | 1.6204 / 60.3 | element 7 |
| 14 | 50.000 | 5.16 | air |  |
| 15 | infinity | 0.4 | 1.5163 / 64.1 | filter or cover glass |
| 16 | infinity | 0.15 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.51 | mm | 0.022 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
