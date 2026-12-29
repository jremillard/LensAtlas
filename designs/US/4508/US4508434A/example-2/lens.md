# Camera lens, 7 elements, 84.96 mm, f/1.4

- lens: US4508434A/example-2
- source: US4508434A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.96
- f_number: 1.4
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Bright medium-range telephoto
lens". It has 7 elements with spherical surfaces only. The focal length is 84.96 mm at f/1.4, with a
half field of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.361 | 9.44 | 1.72916 / 54.7 | element 1 |
| 2 | 558.468 | 0.15 | air |  |
| 3 | 38.904 | 9.6 | 1.64 / 60.1 | element 2 |
| 4 | 79.461 | 2.93 | air |  |
| 5 | 258.287 | 6.72 | 1.71736 / 29.5 | element 3 |
| 6 | 24.08 | 22.39 | air |  |
| 7 | -30.374 | 2.79 | 1.59551 / 39.2 | element 4 |
| 8 | 151.072 | 7.13 | 1.7725 / 49.6 | element 5 |
| 9 | -37.474 | 0.15 | air |  |
| 10 | 89.776 | 2.78 | 1.7725 / 49.6 | element 6 |
| 11 | 1583.604 | 1.36 | air |  |
| 12 | infinity | 2.59 | 1.72916 / 54.7 | element 7 |
| 13 | -388.402 | 40.361372 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.96 | mm | 0.34 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.38 | mm | 0.162 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
