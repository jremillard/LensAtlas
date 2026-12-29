# Zoom lens, 18 elements, 28.77 to 132 mm, f/4 to 4.6

- lens: US4890904A/example-7
- source: US4890904A
- example: Example 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.77 to 132
- f_number: 4 to 4.6
- half_field_deg: 38.6 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system capable of
wide-angle viewing for high zoom ratio". It has 18 elements with spherical surfaces only. The focal
length is 28.77 to 132 mm at f/4 to 4.6, with a half field of 38.6 to 9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d21 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 28.77 | 4 | 38.6 | 1 | 21.56 | 10.15 | 36.992428 |
| 2 | 60.45 | 4.4 | 19.3 | 14.36 | 10.55 | 5.15 | 58.668621 |
| 3 | 132 | 4.6 | 9 | 38.58 | 3 | 1 | 66.620539 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 425.516 | 2.3 | 1.80518 / 25.4 | element 1 |
| 2 | 53.639 | 5.83 | air |  |
| 3 | 152.656 | 4.88 | 1.58913 / 61 | element 2 |
| 4 | -292.371 | 0.1 | air |  |
| 5 | 52.658 | 7.17 | 1.7725 / 49.7 | element 3 |
| 6 | -338.909 | d6 | air |  |
| 7 | 141.965 | 1.6 | 1.83481 / 42.7 | element 4 |
| 8 | 21.556 | 4.63 | air |  |
| 9 | -52.127 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 20.489 | 5.66 | 1.80518 / 25.4 | element 6 |
| 11 | -57.491 | 0.2 | air |  |
| 12 | -48.391 | 1.5 | 1.83481 / 42.7 | element 7 |
| 13 | 330.196 | d13 | air |  |
| 14 | -145.975 | 1.92 | 1.48749 / 70.1 | element 8 |
| 15 | -83.848 | 0.1 | air |  |
| 16 | 33.05 | 5.48 | 1.58144 / 40.8 | element 9 |
| 17 | -90.638 | 1.56 | air |  |
| 18 | -31.634 | 1.7 | 1.84666 / 23.9 | element 10 |
| 19 | -165.547 | 0.1 | air |  |
| 20 | 56.27 | 2 | 1.6968 / 55.5 | element 11 |
| 21 | 91.193 | d21 | air |  |
| 22 | 53.411 | 3.09 | 1.7725 / 49.7 | element 12 |
| 23 | 1075.547 | 0.1 | air |  |
| 24 | 30.976 | 11 | 1.6779 / 55.3 | element 13 |
| 25 | -36.545 | 2 | 1.71736 / 29.5 | element 14 |
| 26 | -61.635 | 0.76 | air |  |
| 27 | -109.923 | 1.7 | 1.834 / 37.2 | element 15 |
| 28 | 14.244 | 6.24 | 1.51454 / 54.7 | element 16 |
| 29 | -338.736 | 0.1 | air |  |
| 30 | 154.64 | 3.43 | 1.68893 / 31.1 | element 17 |
| 31 | -37.261 | 1.96 | air |  |
| 32 | -17.782 | 1.5 | 1.83481 / 42.7 | element 18 |
| 33 | -42.963 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.77 | mm | 0.115 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.98 | mm | 0.148 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 60.45 | mm | 0.242 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.63 | mm | 0.235 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 132 | mm | 0.528 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.57 | mm | 0.266 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
