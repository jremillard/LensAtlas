# Zoom lens, 15 elements, 1 to 1.7 mm, f/2.2 to 3.02

- lens: US8896929B2/table-9
- source: US8896929B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 2.2 to 3.02
- half_field_deg: 12.2 to 7.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/2.2 to 3.02, with a half field of 12.2 to 7.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d14 | d18 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 12.2 | 0.6084 | 0.0774 | 0.0589 | 0.1455 | 0.092 | 0.000123 |
| 2 | 1.304 | 2.51 | 9.35 | 0.3068 | 0.0944 | 0.1543 | 0.1773 | 0.2494 | 0.000143 |
| 3 | 1.7 | 3.02 | 7.15 | 0.0445 | 0.0219 | 0.342 | 0.5124 | 0.0613 | 0.000234 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2285 | 0.107 | 1.72342 / 37.95 | element 1 |
| 2 | -23.7984 | 0.3925 | air |  |
| 3 | -15.5977 | 0.0408 | 1.497 / 81.54 | element 2 |
| 4 | 1.0422 | 0.2685 | air |  |
| 5 | 3.6444 | 0.0552 | 1.58913 / 61.14 | element 3 |
| 6 | -7.5053 | 0.0492 | air |  |
| 7 | -1.3709 | 0.0427 | 1.72047 / 34.71 | element 4 |
| 8 | 0.6475 | 0.0619 | 1.7552 / 27.51 | element 5 |
| 9 | 3.0062 | d9 | air |  |
| 10 | 4.1742 | 0.0281 | 1.64769 / 33.79 | element 6 |
| 11 | 0.6615 | 0.1271 | 1.497 / 81.54 | element 7 |
| 12 | -1.9792 | 0.0028 | air |  |
| 13 | 0.7586 | 0.1113 | 1.58913 / 61.14 | element 8 |
| 14 | -4.4004 | d14 | air |  |
| 15 | 0.6816 | 0.0638 | 1.6968 / 55.53 | element 9 |
| 16 | 0.8205 | 0.0207 | air |  |
| 17 | 1.2045 | 0.0486 | 1.51742 / 52.43 | element 10 |
| 18 | 0.4353 | d18 | air |  |
| 19 | 0.5136 | 0.1439 | 1.7725 / 49.6 | element 11 |
| 20 | -7.0378 | 0.0049 | air |  |
| 21 | -4.229 | 0.0336 | 1.51742 / 52.43 | element 12 |
| 22 | 0.3983 | d22 | air |  |
| 23 | -0.4797 | 0.0342 | 1.53172 / 48.84 | element 13 |
| 24 | 0.6889 | 0.0687 | air |  |
| 25 | 0.9798 | 0.1648 | 1.497 / 81.54 | element 14 |
| 26 | -0.5838 | d26 | air |  |
| 27 | 1.2248 | 0.0975 | 1.7725 / 49.6 | element 15 |
| 28 | -3.9486 | 0.2649 | air |  |
| 29 | infinity | 0.4178 | 1.51633 / 64.14 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.54 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.54 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.54 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
