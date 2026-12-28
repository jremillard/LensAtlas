# Telephoto lens, 13 elements, 292 mm, f/2.88

- lens: US8233223B2/table-2
- source: US8233223B2
- example: Table 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292
- f_number: 2.88
- half_field_deg: 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system and
photographing device including the same". It has 13 elements with spherical surfaces only. The focal
length is 292 mm at f/2.88, with a half field of 4.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.64 | 20.26 | 1.497 / 81.6 | element 1 |
| 2 | -675.53 | 0.5 | air |  |
| 3 | 125.538 | 10.81 | 1.497 / 81.6 | element 2 |
| 4 | 400.966 | 4.02 | air |  |
| 5 | -1054 | 4.6 | 1.8061 / 40.7 | element 3 |
| 6 | 346.222 | 30.71 | air |  |
| 7 | 85.24 | 3.5 | 1.744 / 44.9 | element 4 |
| 8 | 44.107 | 15.64 | 1.497 / 81.6 | element 5 |
| 9 | 197.373 | 19.79 | air |  |
| 10 | 213.977 | 4.24 | 1.80518 / 25.5 | element 6 |
| 11 | -213.977 | 2.3 | 1.883 / 40.8 | element 7 |
| 12 | 72.366 | 36.51 | air |  |
| 13 | infinity | 8.5 | air | stop in the patent, stop |
| 14 | 106.42 | 5.1 | 1.84666 / 23.8 | element 8 |
| 15 | -67.38 | 1.78 | 1.69895 / 30.1 | element 9 |
| 16 | 54.5 | 6.6 | air |  |
| 17 | -89.481 | 1.8 | 1.48749 / 70.4 | element 10 |
| 18 | 92.081 | 5 | air |  |
| 19 | 117.173 | 7.8 | 1.834 / 37.3 | element 11 |
| 20 | -44.418 | 1.8 | 1.84666 / 23.8 | element 12 |
| 21 | -233.292 | 2.32 | air |  |
| 22 | 69.994 | 6.5 | 1.48749 / 70.4 | element 13 |
| 23 | 546.748 | 5 | air |  |
| 24 | infinity | 2 | 1.5168 / 64.2 |  |
| 25 | infinity | 72.52 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292 | mm | 1.17 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
