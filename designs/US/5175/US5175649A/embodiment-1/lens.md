# Camera lens, 6 elements, 10 mm, f/5.1

- lens: US5175649A/embodiment-1
- source: US5175649A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 5.1
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 10 mm at f/5.1, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.7554 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 6.9987 | 3.1377 | air |  |
| 3 | 9.6033 | 1.9 | 1.80518 / 25.43 | element 2 |
| 4 | 13.7811 | 9.242 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 16.2793 | 1.6 | 1.79952 / 42.24 | element 3 |
| 7 | -16.327 | 0.2 | air |  |
| 8 | 7.1862 | 2.0084 | 1.57309 / 42.57 | element 4 |
| 9 | -10.6807 | 3.1905 | 1.80518 / 25.43 | element 5 |
| 10 | 5.2658 | 5.2621 | air |  |
| 11 | 26.3973 | 1.9 | 1.56732 / 42.83 | element 6 |
| 12 | -25.2972 | 5.629 | air |  |
| 13 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 14 | infinity | 1.159604 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
