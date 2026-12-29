# Zoom lens, 15 elements, 1 to 1.7 mm, f/1.7 to 2

- lens: US8896929B2/table-6
- source: US8896929B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 1.7 to 2
- half_field_deg: 16.25 to 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/1.7 to 2, with a half field of 16.25 to 9.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d20 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 16.25 | 0.7224 | 0.0109 | 0.6294 | 0.0407 | 0.0108 | 0.000011 |
| 2 | 1.304 | 1.85 | 12.6 | 0.4319 | 0.1616 | 0.5297 | 0.1236 | 0.1674 | 0.000031 |
| 3 | 1.7 | 2 | 9.65 | 0.1836 | 0.4729 | 0.4212 | 0.2648 | 0.0716 | 0.000137 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.6017 | 0.1165 | 1.80518 / 25.42 | element 1 |
| 2 | -5.6641 | 0.0626 | air |  |
| 3 | 7.7234 | 0.0409 | 1.497 / 81.61 | element 2 |
| 4 | 0.9738 | 0.2088 | air |  |
| 5 | -1.5001 | 0.0387 | 1.6668 / 33.05 | element 3 |
| 6 | 3.1154 | d6 | air |  |
| 7 | 2.8057 | 0.165 | 1.7725 / 49.6 | element 4 |
| 8 | -2.1564 | 0.0043 | air |  |
| 9 | 1.1971 | 0.2299 | 1.618 / 63.33 | element 5 |
| 10 | -1.9137 | 0.0398 | 1.78472 / 25.68 | element 6 |
| 11 | 8.4655 | d11 | air |  |
| 12 | 0.9333 | 0.1951 | 1.60311 / 60.64 | element 7 |
| 13 | 0.5644 | 0.1931 | air |  |
| 14 | -0.9834 | 0.0301 | 1.6134 / 44.27 | element 8 |
| 15 | -6.4588 | d15 | air |  |
| 16 | 7.0306 | 0.094 | 1.80809 / 22.76 | element 9 |
| 17 | -2.0842 | 0.0043 | air |  |
| 18 | 0.9543 | 0.1959 | 1.497 / 81.61 | element 10 |
| 19 | -1.5681 | 0.0366 | 1.51742 / 52.43 | element 11 |
| 20 | -6.8326 | d20 | air |  |
| 21 | 1.8482 | 0.0534 | 1.51742 / 52.43 | element 12 |
| 22 | 0.5759 | 0.3077 | air |  |
| 23 | -0.7127 | 0.0292 | 1.78472 / 25.68 | element 13 |
| 24 | 1.4817 | 0.1733 | 1.72916 / 54.68 | element 14 |
| 25 | -0.8505 | d25 | air |  |
| 26 | 1.207 | 0.1206 | 1.7725 / 49.6 | element 15 |
| 27 | -6.044 | 0.3443 | air |  |
| 28 | infinity | 0.6235 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.756 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.756 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.756 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
