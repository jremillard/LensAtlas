# Camera lens, 6 elements, 10 mm, f/4

- lens: US5270863A/embodiment-6
- source: US5270863A
- example: Embodiment 6, in text.md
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
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.7823 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 7.8134 | 3.1161 | air |  |
| 3 | 9.1395 | 1.9 | 1.80518 / 25.43 | element 2 |
| 4 | 11.788 | 11.428 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 20.2183 | 1.6 | 1.7725 / 49.66 | element 3 |
| 7 | -23.4407 | 0.2 | air |  |
| 8 | 9.0615 | 2.0513 | 1.7725 / 49.66 | element 4 |
| 9 | 59.6821 | 0.5 | air |  |
| 10 | -52.6111 | 3.7641 | 1.80518 / 25.43 | element 5 |
| 11 | 5.7398 | 3.177 | air |  |
| 12 | 17.5525 | 2.3 | 1.51633 / 64.15 | element 6 |
| 13 | -16.786 | 7.494 | air |  |
| 14 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 15 | infinity | 1.159618 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
