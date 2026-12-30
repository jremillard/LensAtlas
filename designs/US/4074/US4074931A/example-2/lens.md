# Zoom lens, 7 elements, 36 to 68.5 mm

- lens: US4074931A/example-2
- source: US4074931A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Variable focal length lens
system". It has 7 elements with spherical surfaces only. The focal length is 36 to 68.5 mm. The
table gives 2 positions.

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

| position | focal length | d6 | d14 |
|---|---|---|---|
| 1 | 36 | 47.085 | 44.608291 |
| 2 | 68.5 | 0.784 | 65.581241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.093 | 1.98 | 1.757 / 47.9 | element 1 |
| 2 | 28.42 | 9.85 | air |  |
| 3 | -119.378 | 1.4 | 1.6935 / 50.8 | element 2 |
| 4 | 79.402 | 3.21 | air |  |
| 5 | 54.563 | 4.99 | 1.77551 / 37.8 | element 3 |
| 6 | -1111.494 | d6 | air |  |
| 7 | 52.129 | 5 | 1.726 / 53.6 | element 4 |
| 8 | -187.526 | 2 | air |  |
| 9 | 35.85 | 6.41 | 1.795 / 45.2 | element 5 |
| 10 | 83.058 | 2.59 | air |  |
| 11 | -122.606 | 13.33 | 1.80518 / 25.4 | element 6 |
| 12 | 26.523 | 3.78 | air |  |
| 13 | 101.957 | 3.8 | 1.757 / 47.9 | element 7 |
| 14 | -47.12 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 68.5 | mm | 0.274 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The text prints "r5 32 54.563", where "32" is a misread equals sign: the radius is 54.563 and the
  thickness 4.99.
