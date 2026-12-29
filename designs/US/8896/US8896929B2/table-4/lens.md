# Zoom lens, 15 elements, 1 to 1.6 mm, f/1.8 to 2.26

- lens: US8896929B2/table-4
- source: US8896929B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.6
- f_number: 1.8 to 2.26
- half_field_deg: 18.65 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.6 mm at
f/1.8 to 2.26, with a half field of 18.65 to 11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d21 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 18.65 | 0.763 | 0.0077 | 0.3676 | 0.3651 | 0.0085 | 0.000272 |
| 2 | 1.265 | 2.02 | 14.85 | 0.4033 | 0.0997 | 0.3928 | 0.3536 | 0.2625 | 0.000442 |
| 3 | 1.6 | 2.26 | 11.85 | 0.078 | 0.2904 | 0.2872 | 0.3081 | 0.5481 | 0.000649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2657 | 0.1403 | 1.71299 / 53.87 | element 1 |
| 2 | -3.3503 | 0.0447 | air |  |
| 3 | 3.8824 | 0.0471 | 1.497 / 81.54 | element 2 |
| 4 | 1.0616 | 0.2699 | air |  |
| 5 | -1.1631 | 0.0406 | 1.54814 / 45.79 | element 3 |
| 6 | 1.5485 | 0.1369 | air |  |
| 7 | 2.1799 | 0.0759 | 1.84661 / 23.78 | element 4 |
| 8 | 8.9482 | d8 | air |  |
| 9 | 3.8113 | 0.043 | 1.78472 / 25.68 | element 5 |
| 10 | 1.516 | 0.1555 | 1.63854 / 55.38 | element 6 |
| 11 | -2.6763 | 0.0044 | air |  |
| 12 | 1.1765 | 0.1338 | 1.618 / 63.33 | element 7 |
| 13 | -19.5184 | d13 | air |  |
| 14 | 0.5651 | 0.0962 | 1.8061 / 33.27 | element 8 |
| 15 | 0.6452 | 0.0871 | air |  |
| 16 | 1.6311 | 0.0321 | 1.60342 / 38.03 | element 9 |
| 17 | 0.5133 | d17 | air |  |
| 18 | -0.8533 | 0.03 | 1.68893 / 31.07 | element 10 |
| 19 | 1.3668 | 0.0043 | air |  |
| 20 | 0.9952 | 0.1453 | 1.8061 / 33.27 | element 11 |
| 21 | -1.1713 | d21 | air |  |
| 22 | -0.5606 | 0.0363 | 1.84661 / 23.78 | element 12 |
| 23 | 1.3607 | 0.1863 | 1.497 / 81.54 | element 13 |
| 24 | -0.8008 | 0.0043 | air |  |
| 25 | 5.3268 | 0.1211 | 1.78472 / 25.68 | element 14 |
| 26 | -1.3606 | d26 | air |  |
| 27 | 1.9814 | 0.1167 | 1.834 / 37.16 | element 15 |
| 28 | -4.0042 | 0.4415 | air |  |
| 29 | infinity | 0.6397 | 1.51633 / 64.14 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.863 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.265 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.863 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 1.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.863 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
