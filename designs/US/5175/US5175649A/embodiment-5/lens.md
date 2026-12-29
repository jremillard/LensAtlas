# Camera lens, 6 elements, 10 mm, f/4

- lens: US5175649A/embodiment-5
- source: US5175649A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 4
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 10 mm at f/4, with a half field of 23 degrees.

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
| 1 | 219.5134 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 9.64 | 3.0363 | air |  |
| 3 | 11.947 | 1.9 | 1.80518 / 28.43 | element 2 |
| 4 | 17.7744 | 16.359 | air |  |
| 5 | 22.3008 | 1.9 | 1.757 / 47.87 | element 3 |
| 6 | -21.5575 | 0.2 | air |  |
| 7 | 7.6777 | 3.4103 | 1.53172 / 48.9 | element 4 |
| 8 | -14.6228 | 3.7264 | 1.78472 / 25.71 | element 5 |
| 9 | 5.7788 | 5.9343 | air |  |
| 10 | 18.1354 | 1.9 | 1.7725 / 49.66 | element 6 |
| 11 | -41.9515 | 4.586 | air |  |
| 12 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 13 | infinity | 1.159961 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 4, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
