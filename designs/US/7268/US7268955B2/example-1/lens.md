# Zoom lens, 21 elements, 35.5 to 98.5 mm, f/2.04

- lens: US7268955B2/example-1
- source: US7268955B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.5 to 98.5
- f_number: 2.04
- half_field_deg: 17.18 to 6.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imager using the same". It has
21 elements with spherical surfaces only. The focal length is 35.5 to 98.5 mm at f/2.04, with a half
field of 17.18 to 6.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 | d25 | d32 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.5 | 2.04 | 17.185 | 1 | 38.2695 | 1.52459 | 7.68136 | 40.08505 |
| 2 | 59.2 | 2.04 | 10.35 | 16.45402 | 16.96303 | 3.78217 | 5.42378 | 45.92751 |
| 3 | 98.5 | 2.04 | 6.225 | 33.0783 | 1.5 | 7.69904 | 1.5069 | 44.74918 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 820.7951 | 4.5 | 1.51633 / 64.14 | element 1 |
| 2 | 75.564 | 5.1817 | air |  |
| 3 | 166.5114 | 7.5 | 1.60311 / 60.64 | element 2 |
| 4 | -1183.3605 | 9.67591 | air |  |
| 5 | 224.0176 | 8.2 | 1.6779 / 55.34 | element 3 |
| 6 | -125 | 4 | 1.76182 / 26.52 | element 4 |
| 7 | 1126.5845 | 7.69638 | air |  |
| 8 | 72.0082 | 10.0679 | 1.497 / 81.54 | element 5 |
| 9 | -229.4539 | d9 | air |  |
| 10 | 117.0783 | 2.4 | 1.51633 / 64.14 | element 6 |
| 11 | 31.789 | 6.3162 | air |  |
| 12 | -171.8247 | 2.2 | 1.48749 / 70.23 | element 7 |
| 13 | 49.6003 | 6.5353 | 1.80518 / 25.42 | element 8 |
| 14 | -78.7899 | 0.7739 | air |  |
| 15 | -138.0585 | 2 | 1.58313 / 59.38 | element 9 |
| 16 | 60.3472 | 6.1954 | air |  |
| 17 | -34.0638 | 2 | 1.69895 / 30.13 | element 10 |
| 18 | -153.1042 | d18 | air |  |
| 19 | infinity | 1.5 | air | stop |
| 20 | 91.9439 | 5.517 | 1.72916 / 54.68 | element 11 |
| 21 | -158.8693 | 0.2 | air |  |
| 22 | 40.7629 | 8.1245 | 1.497 / 81.54 | element 12 |
| 23 | -55.9655 | 1.5463 | air |  |
| 24 | -51.1967 | 2.1 | 1.7495 / 35.28 | element 13 |
| 25 | -116.6645 | d25 | air |  |
| 26 | -109.2818 | 1.9 | 1.62004 / 36.26 | element 14 |
| 27 | 50.872 | 7.9093 | air |  |
| 28 | -24.0531 | 2.1 | 1.62004 / 36.26 | element 15 |
| 29 | -188.1345 | 4.8 | 1.80518 / 25.42 | element 16 |
| 30 | -44.5403 | 0.2 | air |  |
| 31 | -166.3752 | 5.9092 | 1.43875 / 94.93 | element 17 |
| 32 | -32.9776 | d32 | air |  |
| 33 | 504.4982 | 5.8182 | 1.497 / 81.54 | element 18 |
| 34 | -58.8559 | 0.2 | air |  |
| 35 | 105 | 4.8 | 1.48749 / 70.23 | element 19 |
| 36 | -105 | 2.9316 | air |  |
| 37 | -47.2291 | 2.5 | 1.801 / 34.97 | element 20 |
| 38 | 650.4356 | 0.2 | air |  |
| 39 | 60.9814 | 4.6 | 1.72916 / 54.68 | element 21 |
| 40 | infinity | d40 | air |  |
| 41 | infinity | 4.5 | 1.51633 / 64.14 |  |
| 42 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.5 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 59.2 | mm | 0.237 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 98.5 | mm | 0.394 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
