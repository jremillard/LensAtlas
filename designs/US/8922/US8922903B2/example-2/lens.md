# Zoom lens, 15 elements, 1 to 1.7 mm, f/1.7 to 1.99

- lens: US8922903B2/example-2
- source: US8922903B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 1.7 to 1.99
- half_field_deg: 16.2 to 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/1.7 to 1.99, with a half field of 16.2 to 9.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 16.2 | 0.6912 | 0.0109 | 0.6065 | 0.0133 | 0.0108 | 0.000228 |
| 2 | 1.304 | 1.85 | 12.6 | 0.4063 | 0.1412 | 0.5087 | 0.1087 | 0.1678 | 0.000243 |
| 3 | 1.7 | 1.99 | 9.65 | 0.1559 | 0.4088 | 0.4235 | 0.2694 | 0.0751 | 0.000239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1141 | 0.1106 | 1.8 / 29.84 | element 1 |
| 2 | -5.9605 | 0.1609 | air |  |
| 3 | 6.9922 | 0.0408 | 1.497 / 81.61 | element 2 |
| 4 | 0.9641 | 0.2022 | air |  |
| 5 | -1.4778 | 0.0387 | 1.62004 / 36.26 | element 3 |
| 6 | 3.1251 | d6 | air |  |
| 7 | 2.4381 | 0.1585 | 1.7725 / 49.6 | element 4 |
| 8 | -2.2262 | 0.0043 | air |  |
| 9 | 1.1233 | 0.2257 | 1.618 / 63.33 | element 5 |
| 10 | -1.9287 | 0.0397 | 1.7847 / 26.29 | element 6 |
| 11 | 7.0828 | d11 | air |  |
| 12 | 0.9626 | 0.1293 | 1.51633 / 64.14 | element 7 |
| 13 | 0.5559 | 0.1783 | air |  |
| 14 | -0.9978 | 0.0301 | 1.58267 / 46.42 | element 8 |
| 15 | -5.9737 | d15 | air |  |
| 16 | 8.7854 | 0.0844 | 1.80809 / 22.76 | element 9 |
| 17 | -2.358 | 0.0825 | air |  |
| 18 | 0.9649 | 0.1531 | 1.497 / 81.61 | element 10 |
| 19 | -10.9529 | d19 | air |  |
| 20 | 1.9557 | 0.1031 | 1.6779 / 55.34 | element 11 |
| 21 | -2.3178 | 0.0258 | 1.51742 / 52.43 | element 12 |
| 22 | 0.5626 | 0.2732 | air |  |
| 23 | -0.7028 | 0.064 | 1.74077 / 27.79 | element 13 |
| 24 | 1.1915 | 0.1888 | 1.618 / 63.33 | element 14 |
| 25 | -0.7981 | d25 | air |  |
| 26 | 1.1023 | 0.1236 | 1.7725 / 49.6 | element 15 |
| 27 | -8.8006 | 0.3568 | air |  |
| 28 | infinity | 0.623 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.768 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.768 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.768 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
