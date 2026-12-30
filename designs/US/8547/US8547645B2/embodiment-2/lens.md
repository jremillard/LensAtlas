# Camera lens, 9 elements, 59.2 mm, f/2.08

- lens: US8547645B2/embodiment-2
- source: US8547645B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.2
- f_number: 2.08
- half_field_deg: 13.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Lens system". It has 9 elements with
spherical surfaces only. The focal length is 59.2 mm at f/2.08, with a half field of 13.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.46 | 4.8 | 1.7725 / 49.6 | element 1 |
| 2 | -342.785 | 0.1 | air |  |
| 3 | 27.711 | 3.36 | 1.883 / 40.8 | element 2 |
| 4 | 47.168 | 4.428 | air |  |
| 5 | 120.036 | 1.05 | 1.68893 / 31.2 | element 3 |
| 6 | 22.912 | 3.6709 | air |  |
| 7 | infinity | 3.75 | air | stop |
| 8 | -23.071 | 1.5 | 1.80518 / 25.5 | element 4 |
| 9 | 86.255 | 4.5 | 1.58144 / 40.9 | element 5 |
| 10 | -63.297 | 5.26 | 1.883 / 40.8 | element 6 |
| 11 | -34.74 | 0.1 | air |  |
| 12 | 139.071 | 3.32 | 1.83481 / 42.7 | element 7 |
| 13 | -53.652 | 1.0453 | air |  |
| 14 | -100.523 | 4.23 | 1.92286 / 20.9 | element 8 |
| 15 | -47.527 | 4.8 | air |  |
| 16 | -38.705 | 1.2 | 1.92286 / 20.9 | element 9 |
| 17 | -77.326 | 34.9979 | air |  |
| 18 | infinity | 3 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.999893 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.2 | mm | 0.237 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 13, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
