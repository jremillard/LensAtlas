# Telephoto lens, 23 elements, 339.54 mm, f/5.77

- lens: US11029488B2/table-5
- source: US11029488B2
- example: Table 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 339.54
- f_number: 5.77
- half_field_deg: 4.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Rear converter lens and imaging
apparatus". It has 23 elements with spherical surfaces only. The focal length is 339.54 mm at
f/5.77, with a half field of 4.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 437.9481 | 4.34 | 1.48749 / 70.24 | element 1 |
| 2 | -437.9481 | 0.23 | air |  |
| 3 | 88.2356 | 9.23 | 1.497 / 81.54 | element 2 |
| 4 | -318.68 | 1.95 | 1.6516 / 58.62 | element 3 |
| 5 | 184.2906 | 1.05 | air |  |
| 6 | 52.2197 | 2.06 | 1.51742 / 52.43 | element 4 |
| 7 | 35.07 | 10.6 | 1.497 / 81.54 | element 5 |
| 8 | 99.3624 | 10.11 | air |  |
| 9 | 58.2609 | 4.38 | 1.90366 / 31.31 | element 6 |
| 10 | 128.22 | 1.95 | 1.8061 / 40.93 | element 7 |
| 11 | 34.8158 | 16.62 | air |  |
| 12 | 41.4281 | 2.32 | 1.56732 / 42.82 | element 8 |
| 13 | 29.503 | 7.11 | 1.43875 / 94.66 | element 9 |
| 14 | 439.0296 | 8.52 | air |  |
| 15 | infinity | 3.71 | air | stop |
| 16 | 356.6297 | 1.03 | 1.8515 / 40.78 | element 10 |
| 17 | 50.9986 | 2.89 | air |  |
| 18 | -79.33 | 0.9 | 1.72916 / 54.09 | element 11 |
| 19 | 34.971 | 3.28 | 1.84666 / 23.78 | element 12 |
| 20 | 109.9049 | 6.41 | air |  |
| 21 | 130.59 | 2.63 | 1.89286 / 20.36 | element 13 |
| 22 | 45.984 | 7.61 | 1.67003 / 47.2 | element 14 |
| 23 | -108.5346 | 20.15 | air |  |
| 24 | 129.0771 | 5.69 | 1.60342 / 38.03 | element 15 |
| 25 | -82.4767 | 16.42 | air |  |
| 26 | -104.7176 | 1.75 | 1.72916 / 54.68 | element 16 |
| 27 | -1000.2365 | 17.3554 | air |  |
| 28 | -370.3267 | 1.7 | 1.48749 / 70.24 | element 17 |
| 29 | 57.7238 | 7.8583 | 1.56732 / 42.82 | element 18 |
| 30 | -57.7238 | 5.5688 | air |  |
| 31 | -57.3848 | 1.7 | 1.883 / 39.22 | element 19 |
| 32 | 57.3848 | 10.099 | 1.64769 / 33.84 | element 20 |
| 33 | -43.9167 | 1.7 | 1.83481 / 42.74 | element 21 |
| 34 | 313.7482 | 0.2 | air |  |
| 35 | 64.4023 | 8.5923 | 1.51742 / 52.43 | element 22 |
| 36 | -92.5109 | 1.7726 | 2.001 / 29.13 | element 23 |
| 37 | -226.3306 | 38.3473 | air |  |
| 38 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 39 | infinity | 0.001598 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 339.54 | mm | 1.36 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 40.46 | mm | 0.17 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
