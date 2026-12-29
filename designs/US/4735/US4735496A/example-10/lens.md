# Reproduction lens, 5 elements, 88.137 mm

- lens: US4735496A/example-10
- source: US4735496A
- example: Example 10, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.137
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying
zoom lens system". It has 5 elements with spherical surfaces only. The focal length is 88.137 mm,
with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.365 | 2.397 | 1.80518 / 25.4 | element 1 |
| 2 | -71.166 | 2 | air |  |
| 3 | 16.973 | 5.652 | 1.72916 / 54.7 | element 2 |
| 4 | 14.41 | 5.257 | air |  |
| 5 | 41.756 | 2.837 | 1.6516 / 58.5 | element 3 |
| 6 | -41.058 | 5.257 | air |  |
| 7 | -14.526 | 5.731 | 1.72916 / 54.7 | element 4 |
| 8 | -17.078 | 2 | air |  |
| 9 | 71.033 | 2.949 | 1.80518 / 25.4 | element 5 |
| 10 | 42.021 | 74.704817 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.137 | mm | 0.353 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
