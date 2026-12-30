# Telephoto lens, 12 elements, 300 mm, f/2.8

- lens: US4907868A/example-3
- source: US4907868A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2.8
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system for deflecting image". It
has 12 elements with spherical surfaces only. The focal length is 300 mm at f/2.8, with a half field
of 4.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.125 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.045 | 17.9 | 1.43387 / 95.1 | element 1 |
| 2 | -808.652 | 1.23 | air |  |
| 3 | 108.837 | 16.37 | 1.497 / 81.6 | element 2 |
| 4 | -382.854 | 2.74 | air |  |
| 5 | -306.302 | 5.63 | 1.8061 / 40.9 | element 3 |
| 6 | 360.823 | 12.77 | air |  |
| 7 | 53.207 | 6.14 | 1.58913 / 61 | element 4 |
| 8 | 42.716 | 34.49 | air |  |
| 9 | -241.544 | 6.14 | 1.80518 / 25.4 | element 5 |
| 10 | -78.521 | 2.56 | 1.6134 / 43.8 | element 6 |
| 11 | 89.435 | 30.43 | air |  |
| 12 | -322.62 | 5.42 | 1.69895 / 30.1 | element 7 |
| 13 | -57.304 | 2.56 | 1.7725 / 37.4 | element 8 |
| 14 | 1464.781 | 11.38 | air |  |
| 15 | 54.725 | 6.65 | 1.618 / 68.3 | element 9 |
| 16 | 1743.956 | 0.1 | air |  |
| 17 | 67.106 | 3.68 | 1.48749 / 70.2 | element 10 |
| 18 | 179.042 | 5.84 | air |  |
| 19 | -325.511 | 2.05 | 1.60342 / 38 | element 11 |
| 20 | 41.901 | 38.64 | air |  |
| 21 | 130.27 | 5.63 | 1.60729 / 47.2 | element 12 |
| 22 | -159.288 | 10.23 | air |  |
| 23 | infinity | 2.05 | 1.51633 / 64.1 |  |
| 24 | infinity | 71.541532 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
