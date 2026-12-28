# Camera lens, 14 elements, 108.71 mm, f/2.06

- lens: US10139600B2/example-4
- source: US10139600B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 108.71
- f_number: 2.06
- half_field_deg: 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 108.71 mm at f/2.06, with a half field
of 14.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.308 | 4.1739 | 1.95375 / 32.32 | element 1 |
| 2 | 456.5514 | 0.0916 | air |  |
| 3 | 91.2967 | 6.8951 | 1.53775 / 74.7 | element 2 |
| 4 | -213.6548 | 1.7216 | 1.56732 / 42.82 | element 3 |
| 5 | 47.0462 | 5.3074 | 1.883 / 40.76 | element 4 |
| 6 | 109.264 | 1.7362 | air |  |
| 7 | 211.7188 | 1.7016 | 1.6398 / 34.47 | element 5 |
| 8 | 31.7422 | 9.0693 | 1.53775 / 74.7 | element 6 |
| 9 | 537.2566 | 7.3712 | air |  |
| 10 | infinity | 4.8321 | air | stop |
| 11 | -461.3564 | 2.8696 | 1.95906 / 17.47 | element 7 |
| 12 | -82.1465 | 1.298 | 1.8515 / 40.78 | element 8 |
| 13 | 54.5189 | 20.4938 | air |  |
| 14 | -356.0335 | 4.4264 | 1.53775 / 74.7 | element 9 |
| 15 | -43.5657 | 1.541 | 1.68893 / 31.07 | element 10 |
| 16 | -121.0697 | 0.0457 | air |  |
| 17 | 47.6863 | 12.8904 | 1.59522 / 67.73 | element 11 |
| 18 | -76.6387 | 1.9783 | 1.72825 / 28.46 | element 12 |
| 19 | 69.6963 | 6.6427 | air |  |
| 20 | 101.0643 | 6.808 | 2.001 / 29.13 | element 13 |
| 21 | -103.6279 | 18.9064 | air |  |
| 22 | -37.0799 | 1.6096 | 1.5168 / 64.2 | element 14 |
| 23 | -152.7629 | 22.3 | air |  |
| 24 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.016 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108.71 | mm | 0.435 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 25.43 | mm | 0.102 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
