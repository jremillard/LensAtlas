# Camera lens, 7 elements, 10 mm, f/4

- lens: US5175649A/embodiment-2
- source: US5175649A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 10 mm at f/4, with a half field of 23 degrees.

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
| 1 | 33.9736 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 8.7883 | 3.3864 | air |  |
| 3 | -19.3166 | 1 | 1.7725 / 49.66 | element 2 |
| 4 | -45.3282 | 0.4463 | air |  |
| 5 | 18.6458 | 1.9 | 1.80518 / 25.43 | element 3 |
| 6 | 55.1394 | 14.422 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 23.7703 | 1.9 | 1.757 / 47.87 | element 4 |
| 9 | -23.9609 | 0.2 | air |  |
| 10 | 8.1363 | 3.4137 | 1.57309 / 42.57 | element 5 |
| 11 | -15.226 | 3.7917 | 1.80518 / 25.43 | element 6 |
| 12 | 6.0181 | 4.6489 | air |  |
| 13 | 21.1582 | 1.9 | 1.7725 / 49.66 | element 7 |
| 14 | -37.9616 | 7.096 | air |  |
| 15 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 16 | infinity | 1.18328 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
