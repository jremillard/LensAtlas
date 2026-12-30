# Camera lens, 5 elements, 31.82 mm, f/1.99

- lens: US8427765B2/embodiment-6
- source: US8427765B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.82
- f_number: 1.99
- half_field_deg: 23.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Large caliber standard lens". It has
5 elements with spherical surfaces only. The focal length is 31.82 mm at f/1.99, with a half field
of 23.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.891 | 3.47 | 1.70875 / 55.2 | element 1 |
| 2 | 42.004 | 0.33 | air |  |
| 3 | 12.897 | 1.97 | 1.75211 / 25 | element 2 |
| 4 | 9.206 | 5.08 | air |  |
| 5 | infinity | 5.08 | air | stop |
| 6 | -9.077 | 0.66 | 1.80518 / 25.5 | element 3 |
| 7 | -142.976 | 0.23 | air |  |
| 8 | -63.55 | 3.5 | 1.883 / 40.8 | element 4 |
| 9 | -13.119 | 1.3 | air | asphere |
| 10 | -591.202 | 3.51 | 1.883 / 40.8 | element 5 |
| 11 | -23.755 | 21.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0.464885 | 3.164547E-05 | 9.715045E-08 | 2.986636E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.82 | mm | 0.127 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
