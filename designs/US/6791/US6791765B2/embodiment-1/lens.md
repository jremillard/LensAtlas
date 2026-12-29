# Camera lens, 17 elements, 5.1 mm, f/1.75

- lens: US6791765B2/embodiment-1
- source: US6791765B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: 1.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus wide-angle lens". It has
17 elements with spherical surfaces only. The focal length is 5.1 mm at f/1.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.806 | 2 | 1.74319 / 49.3 | element 1 |
| 2 | 23.515 | 7.32 | air |  |
| 3 | 50.506 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 22.567 | 7 | air |  |
| 5 | 133.395 | 1.8 | 1.72915 / 54.7 | element 3 |
| 6 | 34.394 | 5.72 | air |  |
| 7 | 155.694 | 10.38 | 1.497 / 81.5 | element 4 |
| 8 | -31.152 | 7 | air |  |
| 9 | -3948.57 | 6.44 | 1.48749 / 70.2 | element 5 |
| 10 | -28.97 | 0.2 | air |  |
| 11 | -897.003 | 1.7 | 1.88299 / 40.7 | element 6 |
| 12 | 29.996 | 4.41 | air |  |
| 13 | 94.999 | 4 | 1.80517 / 25.4 | element 7 |
| 14 | -25.28 | 2 | 1.7725 / 49.6 | element 8 |
| 15 | 41.209 | 31.5 | air |  |
| 16 | 87.191 | 2 | 1.72915 / 54.7 | element 9 |
| 17 | 10.999 | 5.24 | 1.64769 / 33.8 | element 10 |
| 18 | -82.613 | 5.4 | air |  |
| 19 | infinity | 6 | air | stop |
| 20 | -20.282 | 3 | 1.816 / 46.6 | element 11 |
| 21 | -164.376 | 0.2 | air |  |
| 22 | 42.223 | 6.11 | 1.51633 / 64.1 | element 12 |
| 23 | -30.711 | 8 | air |  |
| 24 | -424.839 | 1.3 | 1.88299 / 40.7 | element 13 |
| 25 | 33.33 | 7.08 | 1.497 / 81.5 | element 14 |
| 26 | -28.278 | 1 | air |  |
| 27 | 96.119 | 1.3 | 1.88299 / 40.7 | element 15 |
| 28 | 22.607 | 5.71 | 1.48749 / 70.2 | element 16 |
| 29 | -63.887 | 0.12 | air |  |
| 30 | 27.654 | 4.89 | 1.48749 / 70.2 | element 17 |
| 31 | -65.16 | 0 | air |  |
| 32 | infinity | 33 | 1.60859 / 46.4 |  |
| 33 | infinity | 13.2 | 1.5168 / 64.1 |  |
| 34 | infinity | 9.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 38.82 | mm | 0.155 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
