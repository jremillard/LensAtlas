# Reproduction lens, 5 elements, 88.661 mm

- lens: US4735496A/example-7
- source: US4735496A
- example: Example 7, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88.661
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying
zoom lens system". It has 5 elements with spherical surfaces only. The focal length is 88.661 mm.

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
| 1 | -41.458 | 1.544 | 1.80518 / 25.4 | element 1 |
| 2 | -72.482 | 2 | air |  |
| 3 | 17.112 | 5.473 | 1.7725 / 49.7 | element 2 |
| 4 | 14.595 | 5.127 | air |  |
| 5 | 42.744 | 2.136 | 1.6968 / 55.5 | element 3 |
| 6 | -42.744 | 5.127 | air |  |
| 7 | -14.595 | 5.473 | 1.7725 / 49.7 | element 4 |
| 8 | -17.112 | 2.222 | air |  |
| 9 | 71.63 | 1.084 | 1.80518 / 25.4 | element 5 |
| 10 | 41.509 | 76.51696 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.661 | mm | 0.355 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
