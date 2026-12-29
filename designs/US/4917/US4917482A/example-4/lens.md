# Camera lens, 15 elements, 36.01 mm, f/3.6

- lens: US4917482A/example-4
- source: US4917482A
- example: Example 4, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.01
- f_number: 3.6
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system
capable of high zoom ratio and having coverage of a wide visual field". It has 15 elements with
spherical surfaces only. The focal length is 36.01 mm at f/3.6, with a half field of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.826 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 30.35 | 0.109 | air |  |
| 3 | 30.661 | 6.655 | 1.60311 / 60.7 | element 2 |
| 4 | 70.885 | 0.1 | air |  |
| 5 | 36.988 | 5.3 | 1.60311 / 60.7 | element 3 |
| 6 | 279.853 | 1.2 | air |  |
| 7 | 125.955 | 1.2 | 1.83481 / 42.7 | element 4 |
| 8 | 17.82 | 4 | air |  |
| 9 | -52.065 | 1.5 | 1.80518 / 25.4 | element 5 |
| 10 | -40.385 | 1 | 1.6968 / 55.5 | element 6 |
| 11 | 24.387 | 4.347 | air |  |
| 12 | 33.936 | 2.498 | 1.80518 / 25.4 | element 7 |
| 13 | 356.199 | 20.543 | air |  |
| 14 | 37.084 | 2.7 | 1.83481 / 42.7 | element 8 |
| 15 | -117.372 | 0.1 | air |  |
| 16 | 21.577 | 2.5 | 1.7725 / 49.6 | element 9 |
| 17 | 50.256 | 0.733 | air |  |
| 18 | 289.39 | 1.1 | 1.80518 / 25.4 | element 10 |
| 19 | 34.461 | 5.345 | air |  |
| 20 | 287.5 | 1 | 1.834 / 37.2 | element 11 |
| 21 | 14.319 | 4.3 | 1.48749 / 70.2 | element 12 |
| 22 | -35.909 | 0.1 | air |  |
| 23 | 83.696 | 2 | 1.60342 / 38 | element 13 |
| 24 | -104.41 | 7.463 | air |  |
| 25 | -43.168 | 1.35 | 1.834 / 37.2 | element 14 |
| 26 | 40.373 | 0.973 | air |  |
| 27 | 42.446 | 4.809 | 1.56732 / 42.8 | element 15 |
| 28 | -32.66 | 40.184553 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.01 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.18 | mm | 0.161 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
