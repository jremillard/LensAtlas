# Reproduction lens, 5 elements, 88.176 mm

- lens: US4735496A/example-6
- source: US4735496A
- example: Example 6, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.176
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying
zoom lens system". It has 5 elements with spherical surfaces only. The focal length is 88.176 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.953 | 2.465 | 1.80518 / 25.4 | element 1 |
| 2 | -74.129 | 2 | air |  |
| 3 | 17.14 | 5.43 | 1.804 / 46.6 | element 2 |
| 4 | 14.537 | 4.771 | air |  |
| 5 | 39.991 | 3.014 | 1.64 / 60.1 | element 3 |
| 6 | -39.991 | 4.771 | air |  |
| 7 | -14.537 | 5.43 | 1.8044 / 46.6 | element 4 |
| 8 | -17.14 | 2.222 | air |  |
| 9 | 74.129 | 2.465 | 1.80518 / 25.4 | element 5 |
| 10 | 42.953 | 75.148757 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.176 | mm | 0.353 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
