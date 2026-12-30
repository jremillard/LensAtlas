# Zoom lens, 14 elements, 9.433 to 46.134 mm

- lens: US4336983A/example-2
- source: US4336983A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 9.433 to 46.134
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Photographic objective stabilized against
change of angular field during focusing". It has 14 elements with spherical surfaces only. The focal
length is 9.433 to 46.134 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 9.433 | not given | not given | 4.605 | 19.951 | 7.298 | 9.501051 |
| 2 | 29.88 | not given | not given | 20.605 | 9.136 | 2.113 | 9.501991 |
| 3 | 40.24 | not given | not given | 22.505 | 3.657 | 5.692 | 9.502953 |
| 4 | 46.134 | not given | not given | 23.205 | 0.541 | 8.108 | 9.503537 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -132.964 | 1.2 | 1.8052 | element 1 |
| 2 | 47.729 | 7.98 | 1.5673 | element 2 |
| 3 | -125.086 | 1.96 | air |  |
| 4 | 71.508 | 6.29 | 1.6968 | element 3 |
| 5 | -114.888 | 0.2 | air |  |
| 6 | 34.212 | 5.4 | 1.6825 | element 4 |
| 7 | 81.805 | d7 | air |  |
| 8 | 363.049 | 0.9 | 1.6935 | element 5 |
| 9 | 12.195 | 2.61 | air |  |
| 10 | -16.671 | 0.9 | 1.6935 | element 6 |
| 11 | 13.785 | 2.79 | 1.8051 | element 7 |
| 12 | -7680.848 | d12 | air |  |
| 13 | 39.088 | 0.9 | 1.6476 | element 8 |
| 14 | 17.07 | 0.54 | air |  |
| 15 | 18.367 | 3.78 | 1.5163 | element 9 |
| 16 | -30.864 | d16 | air |  |
| 17 | infinity | 7.5 | 1.5163 |  |
| 18 | infinity | 1.14 | air |  |
| 19 | infinity | 2.5 | air | stop |
| 20 | 13.405 | 4.64 | 1.6667 | element 10 |
| 21 | 75.664 | 2.24 | air |  |
| 22 | -22.095 | 3 | 1.8051 | element 11 |
| 23 | 33.763 | 3.41 | air |  |
| 24 | 125.654 | 4.2 | 1.6667 | element 12 |
| 25 | -20.054 | 0.3 | air |  |
| 26 | 15.048 | 2.99 | 1.6584 | element 13 |
| 27 | -35.23 | 2.26 | air |  |
| 28 | -14.829 | 0.8 | 1.8051 | element 14 |
| 29 | -78.15 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.433 | mm | 0.0377 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 29.88 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 40.24 | mm | 0.161 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 46.134 | mm | 0.185 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
