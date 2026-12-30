# Camera lens, 6 elements, 7 mm, f/8

- lens: US5448319A/embodiment-1
- source: US5448319A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system for monitor cameras to be
mounted on vehicles". It has 6 elements with spherical surfaces only. The focal length is 7 mm at
f/8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.644 | 1 | 1.6968 / 55.52 | element 1 |
| 2 | 4.287 | 1.51 | air |  |
| 3 | -53.842 | 1 | 1.6968 / 55.52 | element 2 |
| 4 | 12.558 | 2.4 | air |  |
| 5 | infinity | 6.72 | 1.8061 / 40.95 |  |
| 6 | infinity | 1 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 18.599 | 2.47 | 1.68893 / 31.08 | element 3 |
| 9 | -9.812 | 0.2 | air |  |
| 10 | 6.461 | 2.84 | 1.51633 / 64.15 | element 4 |
| 11 | -6.461 | 2.53 | 1.80518 / 25.43 | element 5 |
| 12 | 5.679 | 1.73 | air |  |
| 13 | 58.801 | 2.22 | 1.6968 / 55.52 | element 6 |
| 14 | -7.149 | 5.208 | air |  |
| 15 | infinity | 4.53 | 1.54771 / 62.83 |  |
| 16 | infinity | 0.8 | 1.5242 / 70.2 |  |
| 17 | infinity | 0.999504 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table heading prints the image distance behind the last surface as S = 1.
