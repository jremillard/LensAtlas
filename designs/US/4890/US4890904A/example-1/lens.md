# Zoom lens, 16 elements, 36.1 to 204 mm, f/3.6 to 4.6

- lens: US4890904A/example-1
- source: US4890904A
- example: Example 1, in text.md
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
| 1 | 36.1 | 3.6 | 32.4 | 1.1 | 25.997 | 10.283 | 45.443229 |
| 2 | 204 | 4.6 | 5.9 | 35.289 | 3 | 1.5 | 83.440367 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 234.416 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 61 | 2.161 | air |  |
| 3 | 94.914 | 7 | 1.62041 / 60.3 | element 2 |
| 4 | -404.399 | 0.1 | air |  |
| 5 | 51.921 | 7.7 | 1.6968 / 55.5 | element 3 |
| 6 | -1137.695 | d6 | air |  |
| 7 | 271.485 | 1.5 | 1.83481 / 42.7 | element 4 |
| 8 | 24.146 | 6.681 | air |  |
| 9 | -69.311 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 22.879 | 5.5 | 1.84666 / 23.9 | element 6 |
| 11 | -194.725 | 1.36 | air |  |
| 12 | -45.288 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 743.235 | d13 | air |  |
| 14 | 4092.828 | 3.7 | 1.48749 / 70.1 | element 8 |
| 15 | -50.702 | 0.1 | air |  |
| 16 | 29.231 | 6.1 | 1.48749 / 70.1 | element 9 |
| 17 | -160.443 | 1.819 | air |  |
| 18 | -43.204 | 1.5 | 1.834 / 37.2 | element 10 |
| 19 | -6989.747 | d19 | air |  |
| 20 | 25.909 | 7 | 1.56873 / 63.1 | element 11 |
| 21 | -409.974 | 0.5 | air |  |
| 22 | 236.417 | 1.5 | 1.80518 / 25.4 | element 12 |
| 23 | 72.741 | 3.563 | air |  |
| 24 | 90.389 | 1.5 | 1.834 / 37.2 | element 13 |
| 25 | 20.468 | 7.2 | 1.54814 / 45.8 | element 14 |
| 26 | -92.001 | 0.535 | air |  |
| 27 | 56.501 | 3.9 | 1.58267 / 46.4 | element 15 |
| 28 | -244.088 | 8.163 | air |  |
| 29 | -17.391 | 1.7 | 1.7725 / 49.6 | element 16 |
| 30 | -28.809 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.44 | mm | 0.182 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 204 | mm | 0.816 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 83.43 | mm | 0.334 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
