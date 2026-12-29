# Camera lens, 9 elements, 1 mm, f/3.5

- lens: US4190323A/example-1
- source: US4190323A
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens with high
zoom ratio". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with
a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0189 | 0.1563 | 1.58913 / 61.1 | element 1 |
| 2 | -30.565 | 0.0035 | air |  |
| 3 | 4.7923 | 0.059 | 1.8061 / 40.9 | element 2 |
| 4 | 0.806 | 0.3439 | air |  |
| 5 | -9.3508 | 0.0521 | 1.7865 / 50.2 | element 3 |
| 6 | 2.1211 | 0.0778 | air |  |
| 7 | 1.4414 | 0.158 | 1.7618 / 27.1 | element 4 |
| 8 | 25.5287 | 1.5274 | air |  |
| 9 | 3.3349 | 0.0858 | 1.7725 / 49.6 | element 5 |
| 10 | -6.215 | 0.0035 | air |  |
| 11 | 1.1636 | 0.1691 | 1.5263 / 51.1 | element 6 |
| 12 | 7.3634 | 0.0035 | air |  |
| 13 | 0.6434 | 0.0973 | 1.51823 / 59 | element 7 |
| 14 | 1.1888 | 0.0913 | air |  |
| 15 | 4.9821 | 0.1744 | 1.84666 / 23.9 | element 8 |
| 16 | 0.6116 | 0.1688 | air |  |
| 17 | 3.4938 | 0.132 | 1.54072 / 47.2 | element 9 |
| 18 | -1.2504 | 1.490249 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
