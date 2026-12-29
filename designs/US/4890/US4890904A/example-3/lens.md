# Zoom lens, 16 elements, 36.1 to 204 mm, f/3.6 to 4.6

- lens: US4890904A/example-3
- source: US4890904A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.1 to 204
- f_number: 3.6 to 4.6
- half_field_deg: 32.4 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system capable of
wide-angle viewing for high zoom ratio". It has 16 elements with spherical surfaces only. The focal
length is 36.1 to 204 mm at f/3.6 to 4.6, with a half field of 32.4 to 5.9 degrees. The table gives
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
| 1 | 36.1 | 3.6 | 32.4 | 1 | 23.785 | 12.371 | 40.846222 |
| 2 | 204 | 4.6 | 5.9 | 32.501 | 3.155 | 1.5 | 87.352094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.665 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 59.801 | 1.682 | air |  |
| 3 | 79.533 | 7.1 | 1.58913 / 61 | element 2 |
| 4 | -501.029 | 0.1 | air |  |
| 5 | 52.302 | 7.7 | 1.6968 / 55.5 | element 3 |
| 6 | -2605.157 | d6 | air |  |
| 7 | 311.872 | 1.5 | 1.83481 / 42.7 | element 4 |
| 8 | 24.494 | 7.72 | air |  |
| 9 | -82.168 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 22.118 | 6.2 | 1.84666 / 23.9 | element 6 |
| 11 | -260.732 | 1.874 | air |  |
| 12 | -40.014 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 1919 | d13 | air |  |
| 14 | 2277.644 | 4 | 1.48749 / 70.1 | element 8 |
| 15 | -47.23 | 0.1 | air |  |
| 16 | 34.021 | 7.3 | 1.48749 / 70.1 | element 9 |
| 17 | -82.361 | 1.409 | air |  |
| 18 | -44.731 | 1.5 | 1.834 / 37.2 | element 10 |
| 19 | -2339.268 | d19 | air |  |
| 20 | 24.518 | 10.155 | 1.51821 / 65 | element 11 |
| 21 | -89.639 | 0 | air |  |
| 22 | -89.639 | 1.7 | 1.80518 / 25.4 | element 12 |
| 23 | -629.12 | 3.701 | air |  |
| 24 | 62.283 | 1.5 | 1.834 / 37.2 | element 13 |
| 25 | 18.663 | 7.6 | 1.54072 / 47.2 | element 14 |
| 26 | -395.74 | 0.2 | air |  |
| 27 | 69.236 | 3.918 | 1.64769 / 33.8 | element 15 |
| 28 | -6788.994 | 6.941 | air |  |
| 29 | -16.241 | 1.7 | 1.7725 / 49.6 | element 16 |
| 30 | -26.094 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.84 | mm | 0.163 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 204 | mm | 0.816 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 87.34 | mm | 0.349 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
