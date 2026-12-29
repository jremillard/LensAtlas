# Reproduction lens, 5 elements, 87.34 mm

- lens: US4735496A/example-3
- source: US4735496A
- example: Example 3, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.34
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying
zoom lens system". It has 5 elements with spherical surfaces only. The focal length is 87.34 mm.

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
| 1 | -47.701 | 1.8 | 1.74077 / 27.8 | element 1 |
| 2 | -91.192 | 2 | air |  |
| 3 | 17.115 | 5.522 | 1.7725 / 49.7 | element 2 |
| 4 | 14.577 | 4.01 | air |  |
| 5 | 40.333 | 3.475 | 1.64 / 60.1 | element 3 |
| 6 | -40.333 | 4.01 | air |  |
| 7 | -14.577 | 5.522 | 1.7725 / 49.7 | element 4 |
| 8 | -17.115 | 2.222 | air |  |
| 9 | 91.192 | 1.8 | 1.74077 / 27.8 | element 5 |
| 10 | 47.701 | 75.005728 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.34 | mm | 0.349 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
