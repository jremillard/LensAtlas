# Zoom lens, 15 elements, 4.05 to 79.03 mm, f/1.66 to 2.88

- lens: US8630045B2/example-2
- source: US8630045B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.05 to 79.03
- f_number: 1.66 to 2.88
- half_field_deg: 39.4 to 2.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements with spherical surfaces only. The focal length is 4.05 to 79.03 mm at f/1.66 to 2.88, with
a half field of 39.4 to 2.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 4.05 | 1.66 | 39.4 | 1.02 | 37.3 | 15.08 | 4.05 |
| 2 | 79.03 | 2.88 | 2.3 | 36.68 | 1.64 | 16.07 | 3.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 518.7513 | 2 | 1.755199 / 27.51 | element 1 |
| 2 | 54.9743 | 6.09 | air |  |
| 3 | 86.7609 | 7 | 1.496999 / 81.54 | element 2 |
| 4 | -212.7918 | 0.25 | air |  |
| 5 | 56.678 | 7.7 | 1.496999 / 81.54 | element 3 |
| 6 | -330.2492 | 0.15 | air |  |
| 7 | 41.2703 | 4.4 | 1.712995 / 53.87 | element 4 |
| 8 | 134.3422 | d8 | air |  |
| 9 | 70.6765 | 0.8 | 1.882997 / 40.76 | element 5 |
| 10 | 7.8834 | 4.4 | air |  |
| 11 | -23.1451 | 0.7 | 1.903658 / 31.32 | element 6 |
| 12 | 50.2828 | 0.2 | air |  |
| 13 | 19.2171 | 4.5 | 1.92286 / 20.88 | element 7 |
| 14 | -22.5407 | 0.76 | 1.8061 / 33.27 | element 8 |
| 15 | 101.3185 | d15 | air |  |
| 16 | infinity | 3.2 | air | stop |
| 17 | 61.2722 | 1.2 | 1.92286 / 18.9 | element 9 |
| 18 | 291.2759 | 2.51 | 1.48749 / 70.23 | element 10 |
| 19 | -20.9485 | 1.1 | air |  |
| 20 | -16.6811 | 1.2 | 1.882997 / 40.76 | element 11 |
| 21 | -31.0092 | d21 | air |  |
| 22 | 162.9679 | 3 | 1.618 / 63.33 | element 12 |
| 23 | -24.009 | 0.1 | air |  |
| 24 | 38.64 | 4.21 | 1.496999 / 81.54 | element 13 |
| 25 | -21.1675 | 0.8 | 2.000694 / 25.46 | element 14 |
| 26 | -158.5227 | 0.12 | air |  |
| 27 | 29.964 | 2.5 | 1.620411 / 60.29 | element 15 |
| 28 | -153.5412 | d28 | air |  |
| 29 | infinity | 12.8 | 1.701546 / 41.1 |  |
| 30 | infinity | 3.55 | 1.516798 / 64.2 |  |
| 31 | infinity | 4.22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.05 | mm | 0.0162 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 79.03 | mm | 0.316 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
