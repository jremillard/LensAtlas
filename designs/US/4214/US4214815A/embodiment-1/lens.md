# Camera lens, 6 elements, 1 mm, f/1.8

- lens: US4214815A/embodiment-1
- source: US4214815A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Semi-wide angle objective
lens". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/1.8, with a
half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.101 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9951 | 0.0725 | 1.713 / 53.9 | element 1 |
| 2 | 3.9769 | 0.0024 | air |  |
| 3 | 0.4274 | 0.0483 | 1.58144 / 40.7 | element 2 |
| 4 | 0.2873 | 0.0531 | air |  |
| 5 | 0.3052 | 0.0966 | 1.67003 / 47.3 | element 3 |
| 6 | 0.3126 | 0.2029 | air |  |
| 7 | -0.3341 | 0.0217 | 1.7552 / 27.5 | element 4 |
| 8 | 38.9089 | 0.1329 | 1.6779 / 55.3 | element 5 |
| 9 | -0.3966 | 0.0024 | air |  |
| 10 | 11.2319 | 0.0725 | 1.883 / 40.8 | element 6 |
| 11 | -0.9167 | 0.8461 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8464 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
