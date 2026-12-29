# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4772108A/example-3
- source: US4772108A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.161 | 5.318 | 1.6935 / 53.2 | element 1 |
| 2 | 209.665 | 0.195 | air |  |
| 3 | 82.605 | 8.748 | 1.49782 / 66.8 | element 2 |
| 4 | 40.054 | 18.018 | air |  |
| 5 | 60.953 | 10.802 | 1.834 / 37.2 | element 3 |
| 6 | -251.515 | 7.383 | air |  |
| 7 | -74.114 | 2.851 | 1.60342 / 38 | element 4 |
| 8 | 54.396 | 8.834 | air |  |
| 9 | 121.748 | 1.95 | 1.80518 / 25.4 | element 5 |
| 10 | 44.674 | 11.932 | 1.7725 / 49.6 | element 6 |
| 11 | -65.028 | 0.382 | air |  |
| 12 | -238.986 | 1.95 | 1.834 / 37.2 | element 7 |
| 13 | 74.138 | 16.631 | air |  |
| 14 | 165.046 | 10.861 | 1.717 / 47.9 | element 8 |
| 15 | -88.018 | 84.600417 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
