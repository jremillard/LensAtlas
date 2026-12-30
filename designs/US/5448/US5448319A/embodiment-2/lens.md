# Camera lens, 5 elements, 7 mm, f/5.6

- lens: US5448319A/embodiment-2
- source: US5448319A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 5.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system for monitor cameras to be
mounted on vehicles". It has 5 elements with spherical surfaces only. The focal length is 7 mm at
f/5.6, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.1908 | 1 | 1.6968 / 55.52 | element 1 |
| 2 | 4.9513 | 2.5481 | air |  |
| 3 | infinity | 6.72 | 1.8061 / 40.95 |  |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 18.2502 | 2.2548 | 1.68893 / 31.08 | element 2 |
| 7 | -9.1197 | 0.2 | air |  |
| 8 | 7.2655 | 2.824 | 1.51633 / 64.15 | element 3 |
| 9 | -6.4272 | 2.5415 | 1.80518 / 25.43 | element 4 |
| 10 | 5.9255 | 1.7694 | air |  |
| 11 | 20.6717 | 2.2502 | 1.6968 / 55.52 | element 5 |
| 12 | -8.2429 | 4.6099 | air |  |
| 13 | infinity | 4.53 | 1.54771 / 62.83 |  |
| 14 | infinity | 0.8 | 1.5242 / 70.2 |  |
| 15 | infinity | 1.000331 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table heading prints the image distance behind the last surface as S = 1.
