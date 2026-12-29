# Zoom lens, 15 elements, 1 to 1.7 mm, f/2.2 to 2.87

- lens: US8922903B2/example-7
- source: US8922903B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 2.2 to 2.87
- half_field_deg: 12.3 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/2.2 to 2.87, with a half field of 12.3 to 7.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d14 | d16 | d18 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 12.3 | 0.5502 | 0.0859 | 0.0403 | 0.1581 | 0.1729 | -0.000394 |
| 2 | 1.304 | 2.52 | 9.4 | 0.2695 | 0.0921 | 0.113 | 0.2637 | 0.2691 | -0.000364 |
| 3 | 1.7 | 2.87 | 7.2 | 0.0202 | 0.3829 | 0.2516 | 0.1897 | 0.1629 | -0.000294 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6501 | 0.0902 | 1.72342 / 37.95 | element 1 |
| 2 | -29.4238 | 0.2951 | air |  |
| 3 | -16.486 | 0.0351 | 1.497 / 81.54 | element 2 |
| 4 | 0.6847 | 0.0701 | air |  |
| 5 | -2.819 | 0.0566 | 1.58913 / 61.14 | element 3 |
| 6 | -1.1005 | 0.0536 | air |  |
| 7 | -0.8682 | 0.0352 | 1.72047 / 34.71 | element 4 |
| 8 | 0.8556 | 0.0669 | 1.7552 / 27.51 | element 5 |
| 9 | -58.9959 | d9 | air |  |
| 10 | 1.7739 | 0.0282 | 1.69895 / 30.13 | element 6 |
| 11 | 0.6526 | 0.1071 | 1.497 / 81.54 | element 7 |
| 12 | -3.9237 | 0.0028 | air |  |
| 13 | 0.8556 | 0.0994 | 1.58913 / 61.14 | element 8 |
| 14 | -2.3755 | d14 | air |  |
| 15 | 0.7316 | 0.0558 | 1.51742 / 52.43 | element 9 |
| 16 | 0.4416 | d16 | air |  |
| 17 | 0.4276 | 0.1126 | 1.6968 / 55.53 | element 10 |
| 18 | 0.4648 | d18 | air |  |
| 19 | -0.5336 | 0.0351 | 1.51742 / 52.43 | element 11 |
| 20 | 0.663 | 0.1016 | air |  |
| 21 | 1.1224 | 0.1072 | 1.7725 / 49.6 | element 12 |
| 22 | -0.623 | 0.1376 | air |  |
| 23 | -0.517 | 0.0267 | 1.53172 / 48.84 | element 13 |
| 24 | 0.4947 | 0.1423 | 1.497 / 81.54 | element 14 |
| 25 | -0.8777 | d25 | air |  |
| 26 | 1.2205 | 0.0699 | 1.7725 / 49.6 | element 15 |
| 27 | -15.5847 | 0.2592 | air |  |
| 28 | infinity | 0.421 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.537 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.537 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.537 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
