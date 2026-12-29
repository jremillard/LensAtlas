# Telephoto lens, 7 elements, 100 mm, f/3.5

- lens: US4575198A/example-2
- source: US4575198A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 7 elements with
spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 9.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.14 | 5.32 | 1.62299 / 58.2 | element 1 |
| 2 | -2997.177 | 0.37 | air |  |
| 3 | 31.878 | 4.49 | 1.60311 / 60.7 | element 2 |
| 4 | 177.799 | 1.58 | air |  |
| 5 | -733.248 | 3.18 | 1.72825 / 28.5 | element 3 |
| 6 | 28.834 | 9.78 | air |  |
| 7 | 106.805 | 2.22 | 1.76182 / 26.6 | element 4 |
| 8 | -176.207 | 1.51 | 1.51633 / 64.1 | element 5 |
| 9 | 23.194 | 21.44 | air |  |
| 10 | 47.673 | 2.76 | 1.65844 / 50.9 | element 6 |
| 11 | -116.207 | 1.48 | 1.64769 / 33.8 | element 7 |
| 12 | 194.553 | 43.511877 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
