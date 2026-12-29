# Camera lens, 7 elements, 10 mm, f/4.5

- lens: US5270863A/embodiment-3
- source: US5270863A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 4.5
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 10 mm at f/4.5, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.5293 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 7.1938 | 3.1218 | air |  |
| 3 | -23.2691 | 1 | 1.6968 / 55.52 | element 2 |
| 4 | -50.9141 | 0.2 | air |  |
| 5 | 10.6858 | 1.9 | 1.80518 / 25.43 | element 3 |
| 6 | 15.0281 | 10.406 | air |  |
| 7 | 16.1064 | 1.6 | 1.79952 / 42.24 | element 4 |
| 8 | -22.7496 | 0.2 | air |  |
| 9 | 7.1814 | 2.0113 | 1.57309 / 42.57 | element 5 |
| 10 | -14.0151 | 3.2493 | 1.80518 / 25.43 | element 6 |
| 11 | 5.1904 | 5.278 | air |  |
| 12 | 16.4793 | 1.9 | 1.49216 / 57.5 | element 7 |
| 13 | -16.8958 | 7.831 | air |  |
| 14 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 15 | infinity | 1.15973 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
