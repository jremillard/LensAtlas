# Camera lens, 14 elements, 36.04 mm, f/4.1

- lens: US4917482A/example-1
- source: US4917482A
- example: Example 1, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.04
- f_number: 4.1
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system
capable of high zoom ratio and having coverage of a wide visual field". It has 14 elements with
spherical surfaces only. The focal length is 36.04 mm at f/4.1, with a half field of 32.3 degrees.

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
| 1 | 47.706 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 30.62 | 6.551 | 1.6516 / 58.5 | element 2 |
| 3 | 78.922 | 0.1 | air |  |
| 4 | 38.144 | 5.086 | 1.58913 / 61.2 | element 3 |
| 5 | 186.794 | 1.15 | air |  |
| 6 | 56.199 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 15.503 | 4.469 | air |  |
| 8 | -36.69 | 1.1 | 1.6968 / 55.5 | element 5 |
| 9 | 19.268 | 2.702 | air |  |
| 10 | 25.58 | 2.512 | 1.80518 / 25.4 | element 6 |
| 11 | 322.068 | 16.35 | air |  |
| 12 | 38.467 | 2.242 | 1.834 / 37.2 | element 7 |
| 13 | -151.719 | 0.1 | air |  |
| 14 | 20.598 | 2.2 | 1.7725 / 49.6 | element 8 |
| 15 | 67.722 | 0.604 | air |  |
| 16 | -209.931 | 1 | 1.80518 / 25.4 | element 9 |
| 17 | 37.63 | 4.7 | air |  |
| 18 | 100.585 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | 13.775 | 4.038 | 1.48749 / 70.2 | element 11 |
| 20 | -40.975 | 0.266 | air |  |
| 21 | 268.089 | 2.2 | 1.54072 / 47.2 | element 12 |
| 22 | -32.718 | 8.666 | air |  |
| 23 | -135.195 | 1.3 | 1.8061 / 40.9 | element 13 |
| 24 | 30.293 | 0.608 | air |  |
| 25 | 29.216 | 3.589 | 1.58144 / 40.7 | element 14 |
| 26 | -187.63 | 37.771524 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.04 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.77 | mm | 0.151 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
