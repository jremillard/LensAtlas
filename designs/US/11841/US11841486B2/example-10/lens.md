# Telephoto lens, 16 elements, 87.302 mm, f/1.86

- lens: US11841486B2/example-10
- source: US11841486B2
- example: Example 10, TABLE-US-00037 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.302
- f_number: 1.86
- half_field_deg: 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 16 elements with spherical surfaces only. The focal length is 87.302 mm at f/1.86, with a half
field of 9.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 272.44778 | 3.3 | 2.0509 / 26.94 | element 1 |
| 2 | 1081.40696 | 0.1 | air |  |
| 3 | 89.65014 | 3 | 1.59282 / 68.62 | element 2 |
| 4 | 152.15669 | 0.1 | air |  |
| 5 | 74.09242 | 6 | 1.59282 / 68.62 | element 3 |
| 6 | 263.34977 | 0.1 | air |  |
| 7 | 107.02621 | 1.5 | 1.85896 / 22.73 | element 4 |
| 8 | 78.42749 | 10.01 | 1.76212 / 31.6 | element 5 |
| 9 | -175.82899 | 1 | air |  |
| 10 | -144.21433 | 1.5 | 1.85896 / 22.73 | element 6 |
| 11 | 80.87758 | 4.51 | 1.56883 / 56.36 | element 7 |
| 12 | 716.45491 | 5.217 | air |  |
| 13 | infinity | 5 | air | stop |
| 14 | -38.44224 | 1 | 1.87904 / 40.1 | element 8 |
| 15 | 130.29249 | 6.01 | 1.5941 / 60.47 | element 9 |
| 16 | -33.25476 | 0.6 | air |  |
| 17 | -351.00941 | 4 | 2.00272 / 19.32 | element 10 |
| 18 | -45.80501 | 1.5 | 1.64173 / 39.35 | element 11 |
| 19 | 36.04598 | 15.702 | air |  |
| 20 | 43.30755 | 7.389 | 1.59522 / 67.73 | element 12 |
| 21 | -236.34955 | 0.1 | air |  |
| 22 | 90.49741 | 7.652 | 1.83481 / 42.72 | element 13 |
| 23 | -46.09199 | 1.36 | 1.6727 / 32.1 | element 14 |
| 24 | 27.92315 | 4.075 | air |  |
| 25 | 30.7485 | 9.035 | 1.65463 / 48.36 | element 15 |
| 26 | -201.70415 | 2.1 | air |  |
| 27 | -51.13607 | 1.35 | 1.48749 / 70.44 | element 16 |
| 28 | 76.1289 | 21.401 | air |  |
| 29 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.302 | mm | 0.349 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
