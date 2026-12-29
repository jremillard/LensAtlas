# Zoom lens, 11 elements, 28.987 mm, f/3.85

- lens: US5526187A/embodiment-3
- source: US5526187A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.987
- f_number: 3.85
- half_field_deg: 36.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SamSung Aerospace Industries, Ltd. from the patent "Wide angle zoom lens". It has 11
elements with spherical surfaces only. The focal length is 28.987 mm at f/3.85, with a half field of
36.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.464 | 1.79 | 1.7495 / 35 | element 1 |
| 2 | -32.311 | 0.1 | air |  |
| 3 | -127.426 | 3.5 | 1.63854 / 55.5 | element 2 |
| 4 | -25.565 | 1 | air |  |
| 5 | -17.891 | 5 | 1.835 / 43 | element 3 |
| 6 | 9.029 | 4.95 | 1.69895 / 30.1 | element 4 |
| 7 | -45.408 | 0.1 | air |  |
| 8 | 15.668 | 2.5 | 1.51823 / 59 | element 5 |
| 9 | -10.452 | 4.55 | 1.834 / 37.3 | element 6 |
| 10 | -14.471 | 0.1 | air |  |
| 11 | 76.301 | 2.31 | 1.5168 / 64.2 | element 7 |
| 12 | -10.257 | 5 | 1.84666 | element 8 |
| 13 | -23.028 | 6.903 | air |  |
| 14 | -114.03 | 2.14 | 1.72825 / 28.3 | element 9 |
| 15 | -14.228 | 1.01 | air |  |
| 16 | -13.926 | 1.1 | 1.7725 / 49.6 | element 10 |
| 17 | 73.995 | 3.26 | air |  |
| 18 | -8.981 | 3 | 1.757 / 47.7 | element 11 |
| 19 | -32.427 | 8.004759 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.987 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.98 | mm | 0.0319 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 13 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
