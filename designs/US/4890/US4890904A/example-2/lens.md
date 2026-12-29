# Zoom lens, 16 elements, 36.1 to 204 mm, f/3.6 to 4.6

- lens: US4890904A/example-2
- source: US4890904A
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.1 to 204
- f_number: 3.6 to 4.6
- half_field_deg: 32.5 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system capable of
wide-angle viewing for high zoom ratio". It has 16 elements with spherical surfaces only. The focal
length is 36.1 to 204 mm at f/3.6 to 4.6, with a half field of 32.5 to 5.9 degrees. The table gives
2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 36.1 | 3.6 | 32.5 | 1.1 | 24.223 | 12.702 | 42.355324 |
| 2 | 204 | 4.6 | 5.9 | 33.519 | 3.007 | 1.5 | 87.962627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.056 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 60.943 | 1.986 | air |  |
| 3 | 87.799 | 6.9 | 1.62041 / 60.3 | element 2 |
| 4 | -446.232 | 0.1 | air |  |
| 5 | 52.263 | 7.5 | 1.6968 / 55.5 | element 3 |
| 6 | -1539.288 | d6 | air |  |
| 7 | 253.696 | 1.5 | 1.83481 / 42.7 | element 4 |
| 8 | 24.231 | 7.132 | air |  |
| 9 | -72.365 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 22.39 | 5.8 | 1.84666 / 23.9 | element 6 |
| 11 | -204.482 | 1.771 | air |  |
| 12 | -39.111 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | -14786.242 | 3.9 | 1.48749 / 70.1 | element 8 |
| 15 | -46.931 | 0.1 | air |  |
| 16 | 33.73 | 6.9 | 1.48749 / 70.1 | element 9 |
| 17 | -74.418 | 1.251 | air |  |
| 18 | -43.973 | 1.5 | 1.834 / 37.2 | element 10 |
| 19 | -1350.44 | d19 | air |  |
| 20 | 24.989 | 7.5 | 1.56873 / 63.1 | element 11 |
| 21 | -1805.014 | 0.5 | air |  |
| 22 | 731.881 | 1.5 | 1.80518 / 25.4 | element 12 |
| 23 | 81.179 | 4.267 | air |  |
| 24 | 79.302 | 1.5 | 1.834 / 37.2 | element 13 |
| 25 | 19.901 | 7.3 | 1.54814 / 45.8 | element 14 |
| 26 | -98.365 | 0.4 | air |  |
| 27 | 56.519 | 3.468 | 1.58144 / 40.7 | element 15 |
| 28 | -5453.894 | 8.743 | air |  |
| 29 | -17.153 | 1.7 | 1.7725 / 49.6 | element 16 |
| 30 | -27.052 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.36 | mm | 0.169 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 204 | mm | 0.816 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 87.98 | mm | 0.352 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
