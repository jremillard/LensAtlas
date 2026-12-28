# Zoom lens, 14 elements, 12.748 to 734.949 mm, f/3.9 to 7.81

- lens: US10295807B2/example-9
- source: US10295807B2
- example: Example 9, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.748 to 734.949
- f_number: 3.9 to 7.81
- half_field_deg: 20.4 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 12.748 to 734.949 mm at f/3.9 to 7.81,
with a half field of 20.4 to 0.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d16 |
|---|---|---|---|---|---|---|
| 1 | 12.748 | 3.9 | 20.4 | 7.431 | 206.335 | 1.511 |
| 2 | 80.507 | 4.9 | 3.3 | 92.639 | 98.372 | 24.266 |
| 3 | 734.949 | 7.81 | 0.4 | 124.983 | 5.46 | 84.834 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.92676 | 2.52 | 1.5168 / 64.2 | element 1 |
| 2 | 94.52577 | 19.006 | 1.497 / 81.54 | element 2 |
| 3 | -284.04969 | 1.173 | air |  |
| 4 | 110.32871 | 13.036 | 1.497 / 81.54 | element 3 |
| 5 | infinity | 1.726 | air |  |
| 6 | -783.87662 | 4.124 | 1.72342 / 37.95 | element 4 |
| 7 | 212.69797 | d7 | air |  |
| 8 | 144.41987 | 2.025 | 2.00069 / 25.46 | element 5 |
| 9 | 30.00032 | 4.702 | 1.92286 / 20.88 | element 6 |
| 10 | 54.64235 | 4.667 | air |  |
| 11 | -55.60288 | 1.02 | 1.834 / 37.16 | element 7 |
| 12 | 23.68466 | 4.883 | 1.95906 / 17.47 | element 8 |
| 13 | 66.90974 | d13 | air |  |
| 14 | 94.08195 | 3.95 | 1.713 / 53.87 | element 9 |
| 15 | -25.23538 | 1 | 1.90366 / 31.31 | element 10 |
| 16 | -53.80885 | d16 | air |  |
| 17 | infinity | 3.1 | air | stop |
| 18 | -63.14015 | 1 | 1.7725 / 49.6 | element 11 |
| 19 | -527.19303 | 0.1 | air |  |
| 20 | 22.09258 | 4.835 | 1.618 / 63.33 | element 12 |
| 21 | 34.67478 | 12.727 | air |  |
| 22 | 47.56759 | 4.984 | 1.883 / 40.76 | element 13 |
| 23 | 12.20283 | 3.178 | 1.59551 / 39.24 | element 14 |
| 24 | -230.44814 | 20 | air |  |
| 25 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 22.848 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.748 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 80.507 | mm | 0.322 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 734.949 | mm | 2.94 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
