# Reproduction lens, 5 elements, 87.789 mm

- lens: US4735496A/example-8
- source: US4735496A
- example: Example 8, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.789
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying
zoom lens system". It has 5 elements with spherical surfaces only. The focal length is 87.789 mm.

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
| 1 | -41.222 | 1.411 | 1.80518 / 25.4 | element 1 |
| 2 | -71.989 | 2 | air |  |
| 3 | 17.073 | 5.611 | 1.72 / 50.3 | element 2 |
| 4 | 14.644 | 5.332 | air |  |
| 5 | 45.049 | 2.05 | 1.72916 / 54.7 | element 3 |
| 6 | -45.049 | 5.332 | air |  |
| 7 | -14.644 | 5.623 | 1.72 / 50.3 | element 4 |
| 8 | -17.073 | 2.222 | air |  |
| 9 | 71.989 | 1 | 1.80518 / 25.4 | element 5 |
| 10 | 41.222 | 75.194662 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.789 | mm | 0.351 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
