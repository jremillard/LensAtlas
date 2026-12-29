# Camera lens, 7 elements, 100 mm, f/4

- lens: US5548447A/table-i
- source: US5548447A
- example: Table I, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 29.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.74 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.995 | 4.07 | 1.834 / 37.34 | element 1 |
| 2 | 42.282 | 0.16 | air |  |
| 3 | 29.914 | 4.85 | 1.7859 / 43.93 | element 2 |
| 4 | 41.449 | 0.54 | air |  |
| 5 | 53.065 | 1.62 | 1.80518 / 25.5 | element 3 |
| 6 | 22.314 | 3.31 | air |  |
| 7 | 54.181 | 4.46 | 1.72342 / 37.99 | element 4 |
| 8 | 115.551 | 11.48 | air |  |
| 9 | -52.783 | 3.47 | 1.834 / 37.34 | element 5 |
| 10 | -36.938 | 1.6 | air |  |
| 11 | -24.232 | 1.7 | 1.64769 / 33.9 | element 6 |
| 12 | -453.111 | 0 | air |  |
| 13 | -453.111 | 6.99 | 1.7859 / 43.93 | element 7 |
| 14 | -32.88 | 74.086337 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: a fixed diaphragm stands between the front and the rear lens group.
