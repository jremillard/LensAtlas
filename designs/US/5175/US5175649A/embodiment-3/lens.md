# Camera lens, 7 elements, 10 mm, f/2.8

- lens: US5175649A/embodiment-3
- source: US5175649A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 10 mm at f/2.8, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.0139 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 10.2867 | 3.0936 | air |  |
| 3 | -22.2287 | 1 | 1.7725 / 49.66 | element 2 |
| 4 | -44.9979 | 0.2528 | air |  |
| 5 | 18.6731 | 1.9 | 1.80518 / 25.43 | element 3 |
| 6 | 37.4493 | 18.481 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 31.182 | 1.9 | 1.757 / 47.87 | element 4 |
| 9 | -28.8371 | 0.2 | air |  |
| 10 | 7.8033 | 3.408 | 1.57309 / 42.57 | element 5 |
| 11 | -21.0177 | 3.7286 | 1.80518 / 25.43 | element 6 |
| 12 | 6.0963 | 4.2461 | air |  |
| 13 | 18.57 | 1.9 | 1.7725 / 49.66 | element 7 |
| 14 | -32.8903 | 7.884 | air |  |
| 15 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 16 | infinity | 1.166794 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
