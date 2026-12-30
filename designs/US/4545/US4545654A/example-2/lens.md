# Telephoto lens, 8 elements, 100 mm, f/2.9

- lens: US4545654A/example-2
- source: US4545654A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 3.13
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Bright telephoto lens". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half field
of 3.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.13 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.319 | 4.926 | 1.48749 / 70.1 | element 1 |
| 2 | -56.145 | 0.384 | air |  |
| 3 | 41.75 | 5.167 | 1.497 / 81.6 | element 2 |
| 4 | -178.364 | 1.365 | air |  |
| 5 | -71.199 | 2.43 | 1.7432 / 49.3 | element 3 |
| 6 | 40.589 | 0.458 | air |  |
| 7 | 30.174 | 5.344 | 1.497 / 81.6 | element 4 |
| 8 | -299.029 | 4.264 | air |  |
| 9 | -108.619 | 2.299 | 1.8061 / 40.9 | element 5 |
| 10 | 159.203 | 11.26 | air |  |
| 11 | -441.007 | 2.558 | 1.72151 / 29.2 | element 6 |
| 12 | -68.092 | 12.358 | air |  |
| 13 | 41.764 | 2.078 | 1.51112 / 60.5 | element 7 |
| 14 | 646.371 | 6.727 | air |  |
| 15 | 35.068 | 1.279 | 1.51633 / 64.1 | element 8 |
| 16 | 12.132 | 30.091259 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 30.092 | mm | 0.12 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The back focus is the printed overall length 92.989 less the sum of the thicknesses, 62.897.
