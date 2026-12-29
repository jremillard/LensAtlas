# Zoom lens, 17 elements, 36.06 to 203 mm, f/3.6 to 4.6

- lens: US4890904A/example-4
- source: US4890904A
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.06 to 203
- f_number: 3.6 to 4.6
- half_field_deg: 32.5 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system capable of
wide-angle viewing for high zoom ratio". It has 17 elements with spherical surfaces only. The focal
length is 36.06 to 203 mm at f/3.6 to 4.6, with a half field of 32.5 to 5.9 degrees. The table gives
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 36.06 | 3.6 | 32.5 | 1.23 | 22.304 | 15.502 | 39.15949 |
| 2 | 203 | 4.6 | 5.9 | 34.366 | 3.17 | 1.5 | 80.353628 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.279 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 60.634 | 1.98 | air |  |
| 3 | 89.072 | 6.87 | 1.64 / 60.1 | element 2 |
| 4 | -614.07 | 0.1 | air |  |
| 5 | 51.555 | 7.8 | 1.6968 / 55.5 | element 3 |
| 6 | -2221.231 | d6 | air |  |
| 7 | 334.8 | 1.5 | 1.83481 / 42.7 | element 4 |
| 8 | 24.406 | 6.93 | air |  |
| 9 | -64.7 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 22.5 | 6.1 | 1.84666 / 23.9 | element 6 |
| 11 | -163.12 | 1.46 | air |  |
| 12 | -41.075 | 1.5 | 1.804 / 46.6 | element 7 |
| 13 | 520.629 | d13 | air |  |
| 14 | -540 | 3.9 | 1.48749 / 70.1 | element 8 |
| 15 | -43.2 | 0.1 | air |  |
| 16 | 34.7 | 7.1 | 1.48749 / 70.1 | element 9 |
| 17 | -65.5 | 1.02 | air |  |
| 18 | -42.36 | 1.5 | 1.834 / 37.2 | element 10 |
| 19 | -287.519 | d19 | air |  |
| 20 | 28 | 5.7 | 1.56873 / 63.1 | element 11 |
| 21 | 103.398 | 0.1 | air |  |
| 22 | 45.44 | 6.5 | 1.48749 / 70.1 | element 12 |
| 23 | -68.597 | 2.8 | 1.80518 / 25.4 | element 13 |
| 24 | -101.335 | 1.41 | air |  |
| 25 | -1382.845 | 2.3 | 1.834 / 37.2 | element 14 |
| 26 | 17.287 | 6.8 | 1.54814 / 45.8 | element 15 |
| 27 | -415.056 | 0.55 | air |  |
| 28 | 114 | 5 | 1.6727 / 32.1 | element 16 |
| 29 | -114 | 6.05 | air |  |
| 30 | -17.416 | 1.7 | 1.7725 / 49.6 | element 17 |
| 31 | -28.53 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.06 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.16 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 203 | mm | 0.812 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.35 | mm | 0.321 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
