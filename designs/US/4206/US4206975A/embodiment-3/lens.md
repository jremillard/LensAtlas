# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US4206975A/embodiment-3
- source: US4206975A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type wide-angle lens system".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8926 | 0.1693 | 1.51633 / 64.15 | element 1 |
| 2 | 0.7632 | 0.4423 | air |  |
| 3 | 0.742 | 0.2531 | 1.72 / 43.7 | element 2 |
| 4 | -3.7573 | 0.1484 | air |  |
| 5 | -0.4938 | 0.0537 | 1.74077 / 27.79 | element 3 |
| 6 | 1.7639 | 0.0288 | air |  |
| 7 | -3.1687 | 0.1399 | 1.755 / 52.33 | element 4 |
| 8 | -0.5128 | 0.033 | air |  |
| 9 | 9.9423 | 0.1146 | 1.755 / 52.33 | element 5 |
| 10 | -1.4353 | 0.0775 | air |  |
| 11 | 2.3422 | 0.0855 | 1.53172 / 48.9 | element 6 |
| 12 | 1.7397 | 0.8968 | air |  |
| 13 | infinity | 0.0425 | 1.51633 / 64.15 |  |
| 14 | infinity | -0.111878 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
