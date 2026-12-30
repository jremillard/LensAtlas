# Miniature camera lens, 7 elements, 5.51 mm, f/2.1

- lens: US10025064B2/table-3
- source: US10025064B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.51
- f_number: 2.1
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by RICOH COMPANY, LTD. from the patent "Optical imaging system, camera, and
in-vehicle camera". It has 7 elements. The focal length is 5.51 mm at f/2.1, with a half field of
28.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 28.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.793 | 2.22 | 1.7447 / 43.1 | element 1 |
| 2 | 40.240 | 1 | air |  |
| 3 | 5.854 | 1.2 | 1.6204 / 60.3 | element 2 |
| 4 | 2.238 | 1.4 | air |  |
| 5 | 24.979 | 2.4 | 1.7552 / 27.6 | element 3 |
| 6 | -50.000 | 0.2 | air |  |
| 7 | infinity | 0.3 | air |  |
| 8 | -5.197 | 1.4 | 1.7552 / 27.6 | element 4 |
| 9 | 7.451 | 1.91 | 1.6204 / 60.3 | element 5 |
| 10 | -4.337 | 0.4 | air |  |
| 11 | 45.233 | 1.6 | 1.6204 / 60.3 | element 6 |
| 12 | -7.619 | 0.2 | air |  |
| 13 | 9.881 | 1.43 | 1.6204 / 60.3 | element 7 |
| 14 | 50.000 | 2.3 | air |  |
| 15 | infinity | 1.5 | 1.5163 / 64.1 | filter or cover glass |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.4 | 1.5163 / 64.1 | filter or cover glass |
| 18 | infinity | 1.5 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.51 | mm | 0.022 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
