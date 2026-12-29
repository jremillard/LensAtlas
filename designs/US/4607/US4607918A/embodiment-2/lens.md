# Camera lens, 9 elements, 36 mm, f/2.8

- lens: US4607918A/embodiment-2
- source: US4607918A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 36 mm at f/2.8.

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
| 1 | 95.636 | 2.37 | 1.7847 / 26.22 | element 1 |
| 2 | 30.107 | 11.3 | air |  |
| 3 | -96.301 | 1.71 | 1.7725 / 49.66 | element 2 |
| 4 | 117.179 | 2.48 | air |  |
| 5 | 65.123 | 6.4 | 1.7847 / 26.22 | element 3 |
| 6 | -159.522 | 51.77 | air |  |
| 7 | 135.394 | 3.7 | 1.4875 / 70.15 | element 4 |
| 8 | -101.971 | 0.1 | air |  |
| 9 | 25.66 | 6.85 | 1.51633 / 64.15 | element 5 |
| 10 | 104.695 | 0.1 | air |  |
| 11 | 39.143 | 4.5 | 1.4875 / 70.15 | element 6 |
| 12 | 106.69 | 5.76 | air |  |
| 13 | -67.737 | 5.66 | 1.71736 / 29.51 | element 7 |
| 14 | 23.237 | 3.17 | air |  |
| 15 | 65.718 | 7.49 | 1.713 / 53.84 | element 8 |
| 16 | -25.189 | 2.21 | air |  |
| 17 | -21.751 | 1.5 | 1.744 / 44.73 | element 9 |
| 18 | -42.755 | 38.512584 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
