# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4852984A/example-5
- source: US4852984A
- example: Example 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio". It
has 10 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half field
of 14.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.82 | 8.95 | 1.618 / 63.4 | element 1 |
| 2 | -861.97 | 0.18 | air |  |
| 3 | 107.84 | 6.64 | 1.713 / 53.8 | element 2 |
| 4 | 315.7 | 0.18 | air |  |
| 5 | 57.86 | 14.63 | 1.7725 / 49.6 | element 3 |
| 6 | 479.16 | 0.61 | air |  |
| 7 | 869.28 | 2.44 | 1.7552 / 27.5 | element 4 |
| 8 | 47.09 | 10.21 | air |  |
| 9 | -168.24 | 4.88 | 1.84666 / 23.9 | element 5 |
| 10 | -78.24 | 2.44 | 1.57957 / 53.7 | element 6 |
| 11 | 51.08 | 26.44 | air |  |
| 12 | -40.54 | 2.44 | 1.80518 / 25.4 | element 7 |
| 13 | -673.57 | 9.76 | 1.83481 / 42.7 | element 8 |
| 14 | -53.79 | 0.18 | air |  |
| 15 | 4222.89 | 5.29 | 1.7725 / 49.6 | element 9 |
| 16 | -82.79 | 0.18 | air |  |
| 17 | 66.05 | 5.05 | 1.618 / 63.4 | element 10 |
| 18 | 218.3 | 52.049849 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Misprint: the patent prints the F-number as 1:14. All other examples up to number 8 have 1:1.2 or
  1:1.4, so 1.4 is used.
