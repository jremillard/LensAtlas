# Reproduction lens, 5 elements, 87.519 mm

- lens: US4735496A/example-9
- source: US4735496A
- example: Example 9, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.519
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying
zoom lens system". It has 5 elements with spherical surfaces only. The focal length is 87.519 mm.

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
| 1 | -42.568 | 4.892 | 1.7847 / 26.2 | element 1 |
| 2 | -68.855 | 2 | air |  |
| 3 | 17.101 | 5.761 | 1.803 / 46.7 | element 2 |
| 4 | 14.182 | 4.508 | air |  |
| 5 | 31.588 | 2.415 | 1.48749 / 70.1 | element 3 |
| 6 | -31.588 | 4.508 | air |  |
| 7 | -14.182 | 5.761 | 1.803 / 46.7 | element 4 |
| 8 | -17.101 | 2 | air |  |
| 9 | 69.433 | 4.711 | 1.7847 / 26.2 | element 5 |
| 10 | 42.626 | 74.127187 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.519 | mm | 0.35 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 2, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
