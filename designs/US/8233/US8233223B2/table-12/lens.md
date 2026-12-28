# Telephoto lens, 13 elements, 292 mm, f/2.88

- lens: US8233223B2/table-12
- source: US8233223B2
- example: Table 12, TABLE-US-00012 in text.md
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
| 1 | 112.353 | 20.16 | 1.497 / 81.6 | element 1 |
| 2 | -613.884 | 0.5 | air |  |
| 3 | 131.249 | 11.12 | 1.456 / 90.3 | element 2 |
| 4 | 423.03 | 4.39 | air |  |
| 5 | -739.986 | 4.6 | 1.8061 / 40.7 | element 3 |
| 6 | 417.289 | 31.45 | air |  |
| 7 | 84.948 | 3.6 | 1.74265 / 46.6 | element 4 |
| 8 | 44.16 | 15.93 | 1.497 / 81.6 | element 5 |
| 9 | 198.702 | 20.27 | air |  |
| 10 | 227.202 | 4.3 | 1.80518 / 25.5 | element 6 |
| 11 | -181.577 | 2.3 | 1.883 / 40.8 | element 7 |
| 12 | 74.365 | 43.23 | air |  |
| 13 | infinity | 8 | air | stop in the patent, stop |
| 14 | 118.788 | 4.82 | 1.84536 / 26 | element 8 |
| 15 | -63.528 | 2.5 | 1.69915 / 32.9 | element 9 |
| 16 | 58.76 | 6.45 | air |  |
| 17 | -92.71 | 1.5 | 1.4875 / 70.4 | element 10 |
| 18 | 87.412 | 5.89 | air |  |
| 19 | 125.439 | 7.19 | 1.83821 / 37.9 | element 11 |
| 20 | -43.728 | 1.7 | 1.83916 / 23.9 | element 12 |
| 21 | -209.425 | 0.8 | air |  |
| 22 | 66.167 | 5.83 | 1.497 / 81.6 | element 13 |
| 23 | 360.486 | 4 | air |  |
| 24 | infinity | 2 | 1.5168 / 64.2 |  |
| 25 | infinity | 72.51 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292 | mm | 1.17 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
