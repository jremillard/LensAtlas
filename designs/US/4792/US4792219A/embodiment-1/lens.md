# Camera lens, 9 elements, 100 mm, f/2.06

- lens: US4792219A/embodiment-1
- source: US4792219A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.06
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture long focus macro lens
system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/2.06, with
a half field of 13.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.8532 | 7.5747 | 1.6968 / 55.52 | element 1 |
| 2 | 532.6931 | 0.1667 | air |  |
| 3 | 41.0347 | 14.3074 | 1.72916 / 54.68 | element 2 |
| 4 | 67.1244 | 1.5356 | air |  |
| 5 | 107.3643 | 3.7992 | 1.7552 / 27.51 | element 3 |
| 6 | 26.5468 | 11.111 | air |  |
| 7 | infinity | 8.4444 | air | stop |
| 8 | -40.6335 | 2.1034 | 1.59551 / 39.21 | element 4 |
| 9 | -196.7001 | 1.2222 | air |  |
| 10 | -210.213 | 6.5243 | 1.7725 / 49.66 | element 5 |
| 11 | -75.2851 | 0.1667 | air |  |
| 12 | 94.4283 | 4.4446 | 1.7725 / 49.66 | element 6 |
| 13 | -145.0659 | 1.1446 | air |  |
| 14 | -1186.8929 | 1.3334 | 1.51112 / 60.48 | element 7 |
| 15 | 59.0557 | 1.5361 | air |  |
| 16 | 122.7515 | 2.9908 | 1.5927 / 35.29 | element 8 |
| 17 | 83.3012 | 2.2733 | air |  |
| 18 | 106.2897 | 8.9957 | 1.62041 / 60.27 | element 9 |
| 19 | -103.6011 | 43.496248 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
