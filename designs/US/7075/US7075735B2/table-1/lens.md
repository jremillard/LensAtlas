# Camera lens, 7 elements, 5 mm, f/1.8

- lens: US7075735B2/table-1
- source: US7075735B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 1.8
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Stereo imaging system". It has 7 elements with
spherical surfaces only. The focal length is 5 mm at f/1.8, with a half field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.993 | 2 | 1.72916 / 54.68 | element 1 |
| 2 | 15.223 | 4 | air |  |
| 3 | infinity | 2.26 | 1.7725 / 49.6 | element 2 |
| 4 | 22.203 | 1.1 | air |  |
| 5 | 31.402 | 3 | 1.78472 / 25.68 | element 3 |
| 6 | 358.141 | 17 | air |  |
| 7 | infinity | 49.76 | air |  |
| 8 | infinity | 8.24 | air | stop |
| 9 | 18.41 | 3.13 | 1.7725 / 49.6 | element 4 |
| 10 | -116.92 | 0.1 | air |  |
| 11 | 11.528 | 2.7 | 1.72916 / 54.68 | element 5 |
| 12 | 31.126 | 1 | air |  |
| 13 | infinity | 1.5 | 1.84666 / 23.78 | element 6 |
| 14 | 9.136 | 3.14 | air |  |
| 15 | 13.443 | 2.38 | 1.51633 / 64.14 | element 7 |
| 16 | -193.123 | 11.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
