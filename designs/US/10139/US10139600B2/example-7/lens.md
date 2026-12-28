# Camera lens, 14 elements, 109.87 mm, f/2.08

- lens: US10139600B2/example-7
- source: US10139600B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 109.87
- f_number: 2.08
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 109.87 mm at f/2.08, with a half field
of 14.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.6329 | 4.0685 | 1.95375 / 32.32 | element 1 |
| 2 | 265.6927 | 0.1 | air |  |
| 3 | 84.9775 | 5.9801 | 1.497 / 81.61 | element 2 |
| 4 | -867.6957 | 0.5145 | air |  |
| 5 | infinity | 1.85 | 1.51742 / 52.43 | element 3 |
| 6 | 68.1251 | 4.5996 | 1.883 / 39.22 | element 4 |
| 7 | 182.1538 | 1.5902 | air |  |
| 8 | infinity | 1.7714 | 1.6398 / 34.49 | element 5 |
| 9 | 34.1208 | 9.6667 | 1.55032 / 75.5 | element 6 |
| 10 | infinity | 8.1424 | air |  |
| 11 | infinity | 4.4073 | air | stop |
| 12 | 2866.8705 | 3.598 | 1.84913 / 22.54 | element 7 |
| 13 | -65.5911 | 1.5184 | 1.883 / 39.22 | element 8 |
| 14 | 53.9698 | 19.9236 | air |  |
| 15 | -270.5866 | 3.9948 | 1.59319 / 67.9 | element 9 |
| 16 | -53.9096 | 1.6333 | 1.68893 / 31.16 | element 10 |
| 17 | -102.2223 | 0.1 | air |  |
| 18 | 49.5222 | 10.4064 | 1.59319 / 67.9 | element 11 |
| 19 | -79.5798 | 1.8404 | 1.76182 / 26.61 | element 12 |
| 20 | 79.5798 | 10.9962 | air |  |
| 21 | 115.6491 | 6.9901 | 2.001 / 29.13 | element 13 |
| 22 | -96.9807 | 16.9467 | air |  |
| 23 | -42.5912 | 2.3004 | 1.5168 / 64.2 | element 14 |
| 24 | 442.752 | 21.1551 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.0297 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 109.87 | mm | 0.439 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 24.29 | mm | 0.0972 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
