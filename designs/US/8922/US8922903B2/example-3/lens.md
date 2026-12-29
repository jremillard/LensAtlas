# Zoom lens, 15 elements, 1 to 1.7 mm, f/1.7 to 2

- lens: US8922903B2/example-3
- source: US8922903B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 1.7 to 2
- half_field_deg: 16.2 to 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/1.7 to 2, with a half field of 16.2 to 9.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d21 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 16.2 | 0.6657 | 0.0121 | 0.5933 | 0.0357 | 0.0828 | -0.000073 |
| 2 | 1.304 | 1.85 | 12.6 | 0.3842 | 0.1518 | 0.4969 | 0.1307 | 0.226 | -0.000042 |
| 3 | 1.7 | 2 | 9.65 | 0.1445 | 0.4562 | 0.4002 | 0.2881 | 0.1007 | -0.000136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9061 | 0.1199 | 1.8 / 29.84 | element 1 |
| 2 | -6.449 | 0.1456 | air |  |
| 3 | 6.7063 | 0.0408 | 1.497 / 81.61 | element 2 |
| 4 | 0.9373 | 0.2138 | air |  |
| 5 | -1.4738 | 0.0387 | 1.6398 / 34.46 | element 3 |
| 6 | 3.1127 | d6 | air |  |
| 7 | 2.5885 | 0.1606 | 1.7725 / 49.6 | element 4 |
| 8 | -2.1635 | 0.0043 | air |  |
| 9 | 1.1169 | 0.2316 | 1.618 / 63.33 | element 5 |
| 10 | -1.8419 | 0.0398 | 1.7552 / 27.51 | element 6 |
| 11 | 5.9409 | d11 | air |  |
| 12 | 1.1153 | 0.1003 | 1.7859 / 44.2 | element 7 |
| 13 | 2.866 | 0.01 | air |  |
| 14 | 4.2532 | 0.0463 | 1.51742 / 52.43 | element 8 |
| 15 | 0.5471 | 0.1817 | air |  |
| 16 | -1.0696 | 0.0301 | 1.70154 / 41.24 | element 9 |
| 17 | -6.3656 | d17 | air |  |
| 18 | 10.5946 | 0.0868 | 1.80809 / 22.76 | element 10 |
| 19 | -2.0337 | 0.0642 | air |  |
| 20 | 0.9453 | 0.2148 | 1.497 / 81.61 | element 11 |
| 21 | -7.873 | d21 | air |  |
| 22 | 1.6706 | 0.0471 | 1.51742 / 52.43 | element 12 |
| 23 | 0.5839 | 0.2592 | air |  |
| 24 | -0.768 | 0.0292 | 1.7847 / 26.29 | element 13 |
| 25 | 1.1979 | 0.1758 | 1.72916 / 54.68 | element 14 |
| 26 | -0.8943 | d26 | air |  |
| 27 | 1.1561 | 0.1201 | 1.7725 / 49.6 | element 15 |
| 28 | -7.4299 | 0.3421 | air |  |
| 29 | infinity | 0.623 | 1.51633 / 64.14 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.753 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.753 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.753 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
