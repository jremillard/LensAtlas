# Camera lens, 9 elements, 50 mm, f/2.1

- lens: US11994745B2/table-10
- source: US11994745B2
- example: Table 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 2.1
- half_field_deg: 18.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Optical system and imaging device". It has 9
elements with spherical surfaces only. The focal length is 50 mm at f/2.1, with a half field of 18.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.968 | 2.938 | 1.8081 / 22.76 | element 1 |
| 2 | 38.031 | 0.1 | air |  |
| 3 | 18.456 | 6.8 | 1.5503 / 75.5 | element 2 |
| 4 | -160.456 | 0.997 | air |  |
| 5 | -137.028 | 1.012 | 1.5174 / 52.15 | element 3 |
| 6 | 12.474 | 4.895 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | -20.053 | 1.612 | 1.8548 / 24.8 | element 4 |
| 9 | 24.745 | 5.303 | 1.5503 / 75.5 | element 5 |
| 10 | -39.489 | 0.1 | air |  |
| 11 | 91.863 | 3.638 | 1.881 / 40.14 | element 6 |
| 12 | -42.288 | 0.1 | air |  |
| 13 | 18.442 | 5.408 | 1.5503 / 75.5 | element 7 |
| 14 | -370.245 | 3.968 | 1.5174 / 52.2 | element 8 |
| 15 | 15.088 | 6.342 | air |  |
| 16 | 61.068 | 2.363 | 1.9459 / 17.98 | element 9 |
| 17 | -250.02 | 23.29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
