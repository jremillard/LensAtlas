# Camera lens, 16 elements, 36.11 mm, f/3.6

- lens: US4917482A/example-5
- source: US4917482A
- example: Example 5, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.11
- f_number: 3.6
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system
capable of high zoom ratio and having coverage of a wide visual field". It has 16 elements with
spherical surfaces only. The focal length is 36.11 mm at f/3.6, with a half field of 32.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.368 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 29.67 | 0 | air |  |
| 3 | 29.67 | 6.137 | 1.60311 / 60.7 | element 2 |
| 4 | 69.013 | 0.1 | air |  |
| 5 | 39.609 | 5.3 | 1.60311 / 60.7 | element 3 |
| 6 | 262.071 | 1.2 | air |  |
| 7 | 133.017 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 17.481 | 4 | air |  |
| 9 | -53.536 | 1.5 | 1.80518 / 25.4 | element 5 |
| 10 | -41.879 | 1.2 | 1.6968 / 55.5 | element 6 |
| 11 | 24.141 | 3.146 | air |  |
| 12 | 34.754 | 1.7 | 1.80518 / 25.4 | element 7 |
| 13 | 71.983 | 0.3 | air |  |
| 14 | 41.717 | 1.5 | 1.80518 / 25.4 | element 8 |
| 15 | 115.126 | 20.349 | air |  |
| 16 | 32.925 | 2.9 | 1.83481 / 42.7 | element 9 |
| 17 | -108.673 | 0.1 | air |  |
| 18 | 21.713 | 2.5 | 1.7725 / 49.6 | element 10 |
| 19 | 53.475 | 0.722 | air |  |
| 20 | 779.405 | 1.1 | 1.80518 / 25.4 | element 11 |
| 21 | 32.872 | 4.732 | air |  |
| 22 | 305.579 | 1 | 1.834 / 37.2 | element 12 |
| 23 | 13.71 | 4.3 | 1.48749 / 70.2 | element 13 |
| 24 | -38.43 | 0.1 | air |  |
| 25 | 81.192 | 2 | 1.60342 / 38 | element 14 |
| 26 | -97.926 | 6.236 | air |  |
| 27 | -46.358 | 1.35 | 1.834 / 37.2 | element 15 |
| 28 | 40 | 1.494 | air |  |
| 29 | 44.344 | 4.941 | 1.56732 / 42.8 | element 16 |
| 30 | -33.411 | 40.503329 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.11 | mm | 0.144 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.5 | mm | 0.162 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
