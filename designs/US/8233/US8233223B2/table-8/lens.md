# Telephoto lens, 13 elements, 292 mm, f/2.88

- lens: US8233223B2/table-8
- source: US8233223B2
- example: Table 8, TABLE-US-00008 in text.md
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
| 1 | 112.178 | 20.69 | 1.497 / 81.6 | element 1 |
| 2 | -574.159 | 0.5 | air |  |
| 3 | 132.994 | 11.27 | 1.43384 / 95.2 | element 2 |
| 4 | 413.831 | 4.62 | air |  |
| 5 | -632.93 | 4.6 | 1.8061 / 40.7 | element 3 |
| 6 | 471.546 | 31.69 | air |  |
| 7 | 84.14 | 3.6 | 1.74068 / 46.7 | element 4 |
| 8 | 44.135 | 15.45 | 1.497 / 81.6 | element 5 |
| 9 | 198.102 | 20.48 | air |  |
| 10 | 232.554 | 4.3 | 1.80518 / 25.5 | element 6 |
| 11 | -182.639 | 2.3 | 1.883 / 40.8 | element 7 |
| 12 | 74.897 | 42.17 | air |  |
| 13 | infinity | 8 | air | stop in the patent, stop |
| 14 | 119.715 | 4.84 | 1.84541 / 27 | element 8 |
| 15 | -63.058 | 2.67 | 1.69958 / 34.2 | element 9 |
| 16 | 59.449 | 7.11 | air |  |
| 17 | -92.408 | 1.5 | 1.49 / 70.1 | element 10 |
| 18 | 87.06 | 5.37 | air |  |
| 19 | 130.295 | 7.13 | 1.83954 / 37.9 | element 11 |
| 20 | -42.709 | 1.7 | 1.83498 / 24 | element 12 |
| 21 | -197.835 | 0.8 | air |  |
| 22 | 63.883 | 5.52 | 1.497 / 81.6 | element 13 |
| 23 | 291.663 | 4.11 | air |  |
| 24 | infinity | 2 | 1.5168 / 64.2 |  |
| 25 | infinity | 72.61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292 | mm | 1.17 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
