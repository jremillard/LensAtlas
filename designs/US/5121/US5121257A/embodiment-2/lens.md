# Reproduction lens, 7 elements, 100 mm, f/4.5

- lens: US5121257A/embodiment-2
- source: US5121257A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Lens for reading original". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of
19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.337 | 13.42 | 1.74435 / 52.4 | element 1 |
| 2 | -199.229 | 1.44 | 1.61673 / 43.6 | element 2 |
| 3 | 23.973 | 0.94 | air |  |
| 4 | 34.145 | 1.28 | 1.48915 / 70 | element 3 |
| 5 | 14.094 | 5.44 | 1.4572 / 89.8 | element 4 |
| 6 | 61.068 | 6.71 | air |  |
| 7 | -49.575 | 7.16 | 1.49845 / 81.2 | element 5 |
| 8 | -21.931 | 0.51 | air |  |
| 9 | -19.177 | 3.96 | 1.61673 / 43.6 | element 6 |
| 10 | 137.175 | 15.33 | 1.79196 / 47.1 | element 7 |
| 11 | -41.701 | 88.43 | air |  |
| 12 | infinity | 1 | 1.51825 / 63.9 |  |
| 13 | infinity | -22.036232 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
