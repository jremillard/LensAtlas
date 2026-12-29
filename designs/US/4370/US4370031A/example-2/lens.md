# Camera lens, 8 elements, 100 mm, f/3.5

- lens: US4370031A/example-2
- source: US4370031A
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom objective of small size". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 29
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.008 | 5.13 | 1.66892 / 45 | element 1 |
| 2 | 58.976 | 24.68 | air |  |
| 3 | -301.507 | 4.36 | 1.51633 / 64.1 | element 2 |
| 4 | 284.051 | 2.3 | air |  |
| 5 | 89.933 | 7.97 | 1.7552 / 27.5 | element 3 |
| 6 | 154.755 | 87.97 | air |  |
| 7 | 126.296 | 7.67 | 1.6968 / 55.5 | element 4 |
| 8 | -641.638 | 0.26 | air |  |
| 9 | 58.172 | 8.83 | 1.60311 / 60.7 | element 5 |
| 10 | 186.65 | 5.9 | air |  |
| 11 | 71.955 | 8.04 | 1.60311 / 60.7 | element 6 |
| 12 | 105.556 | 2.69 | air |  |
| 13 | 1604.26 | 6.32 | 1.80518 / 25.4 | element 7 |
| 14 | 43.765 | 19.03 | air |  |
| 15 | 265.422 | 6.79 | 1.63636 / 35.4 | element 8 |
| 16 | -123.904 | 104.397386 | air | to the image |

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
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
