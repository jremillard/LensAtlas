# Zoom lens, 17 elements, 153.69 to 439.5 mm

- lens: US9645367B2/table-13
- source: US9645367B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 153.69 to 439.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 17 elements
with spherical surfaces only. The focal length is 153.69 to 439.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d15 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 153.69 | not given | not given | 7.429 | 54.983 | 33.852 | 22.471 | 49.156874 |
| 2 | 260 | not given | not given | 68.732 | 28.314 | 25.901 | 14.25 | 65.327735 |
| 3 | 439.5 | not given | not given | 121.137 | 11.274 | 12.241 | 1.6 | 91.643616 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.584 | 3.1 | 1.8061 / 40.9 | element 1 |
| 2 | 116.42 | 9.566 | 1.497 / 81.6 | element 2 |
| 3 | 3346.979 | 0.1 | air |  |
| 4 | 156.028 | 8.668 | 1.497 / 81.6 | element 3 |
| 5 | -1042.449 | d5 | air |  |
| 6 | 113.388 | 4.558 | 1.72825 / 28.5 | element 4 |
| 7 | -499.442 | 1.55 | 1.7432 / 49.3 | element 5 |
| 8 | 61.92 | d8 | air |  |
| 9 | 71.297 | 4.197 | 1.497 / 81.6 | element 6 |
| 10 | 4696.152 | 2.019 | air |  |
| 11 | -82.677 | 1.5 | 1.7859 / 44.2 | element 7 |
| 12 | 124.339 | 1 | air |  |
| 13 | 69.926 | 3.905 | 1.7495 / 35.3 | element 8 |
| 14 | 241.306 | 4.12 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 156.185 | 2.5 | 1.76182 / 26.5 | element 9 |
| 17 | 72.867 | 1.169 | air |  |
| 18 | 135.095 | 5.325 | 1.48749 / 70.2 | element 10 |
| 19 | -78.891 | 0.1 | air |  |
| 20 | 215.14 | 6.978 | 1.62299 / 58.2 | element 11 |
| 21 | -41.25 | 1.4 | 1.79952 / 42.2 | element 12 |
| 22 | -300.059 | 0.1 | air |  |
| 23 | 64.592 | 5.335 | 1.58913 / 61.2 | element 13 |
| 24 | -196.277 | d24 | air |  |
| 25 | 124.996 | 1.5 | 1.83481 / 42.7 | element 14 |
| 26 | 40.795 | 2.917 | air |  |
| 27 | 1026.876 | 5.521 | 1.71736 / 29.5 | element 15 |
| 28 | -39.392 | 2.2 | 1.497 / 81.6 | element 16 |
| 29 | 262.27 | 18.075 | air |  |
| 30 | -45.243 | 1.5 | 1.816 / 46.6 | element 17 |
| 31 | -130.11 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 153.69 | mm | 0.615 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 49.15 | mm | 0.197 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 260 | mm | 1.04 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.32 | mm | 0.261 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 439.5 | mm | 1.76 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 91.63 | mm | 0.367 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
