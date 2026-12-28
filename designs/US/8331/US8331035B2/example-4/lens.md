# Zoom lens, 13 elements, 40.62 to 146.36 mm, f/4.08 to 5.71

- lens: US8331035B2/example-4
- source: US8331035B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.62 to 146.36
- f_number: 4.08 to 5.71
- half_field_deg: 15.77 to 4.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 13 elements with
spherical surfaces only. The focal length is 40.62 to 146.36 mm at f/4.08 to 5.71, with a half field
of 15.77 to 4.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 40.62 | 4.08 | 15.765 | 2.04 | 17.62 | 9.46 | 15.51 |
| 2 | 77.66 | 4.39 | 8.105 | 33.67 | 5.12 | 11.45 | 20.42 |
| 3 | 146.36 | 5.71 | 4.31 | 57.93 | 1 | 1.09 | 45.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.785 | 5.1 | 1.48749 / 70.23 | element 1 |
| 2 | -95.673 | 1.65 | air |  |
| 3 | -91.63 | 2.1 | 1.80518 / 25.42 | element 2 |
| 4 | -183.616 | d4 | air |  |
| 5 | 124.018 | 1.21 | 1.72916 / 54.68 | element 3 |
| 6 | 18.326 | 1.31 | air |  |
| 7 | 19.247 | 2.13 | 1.84666 / 23.78 | element 4 |
| 8 | 34.161 | 2.04 | air |  |
| 9 | -33.35 | 1 | 1.713 / 53.87 | element 5 |
| 10 | -210.033 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 42.697 | 2.39 | 1.51633 / 64.14 | element 6 |
| 13 | -76.824 | 0.14 | air |  |
| 14 | 20.663 | 3.72 | 1.48749 / 70.23 | element 7 |
| 15 | -50.841 | 1 | 1.90366 / 31.32 | element 8 |
| 16 | -323.095 | 8.54 | air |  |
| 17 | -48.67 | 1.8 | 1.834 / 37.16 | element 9 |
| 18 | 22.896 | 2.22 | air |  |
| 19 | 62.854 | 2.64 | 1.51633 / 64.14 | element 10 |
| 20 | -31.114 | 0.15 | air |  |
| 21 | 28.683 | 2.87 | 1.60311 / 60.64 | element 11 |
| 22 | -73.338 | d22 | air |  |
| 23 | -28.784 | 1.24 | 1.648 / 22 | element 12 |
| 24 | -20.986 | 5.52 | air |  |
| 25 | -19 | 1 | 1.57099 / 50.8 | element 13 |
| 26 | 3214.295 | d26 | air |  |
| 27 | infinity | 4.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.62 | mm | 0.162 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 77.66 | mm | 0.311 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 146.36 | mm | 0.585 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
