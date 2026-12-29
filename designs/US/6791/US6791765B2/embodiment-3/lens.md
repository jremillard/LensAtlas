# Camera lens, 17 elements, 5.11 mm, f/1.55

- lens: US6791765B2/embodiment-3
- source: US6791765B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 1.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus wide-angle lens". It has
17 elements with spherical surfaces only. The focal length is 5.11 mm at f/1.55.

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
| 1 | 55.538 | 2 | 1.74319 / 49.3 | element 1 |
| 2 | 27.343 | 7.79 | air |  |
| 3 | 54.534 | 1.9 | 1.804 / 46.6 | element 2 |
| 4 | 28.075 | 7.16 | air |  |
| 5 | 109.549 | 1.8 | 1.72915 / 54.7 | element 3 |
| 6 | 39.127 | 7.5 | air |  |
| 7 | -960.816 | 8.78 | 1.497 / 81.5 | element 4 |
| 8 | -34.883 | 2.4 | air |  |
| 9 | -264.758 | 19.25 | 1.48749 / 70.2 | element 5 |
| 10 | -31.924 | 0.2 | air |  |
| 11 | -149.962 | 1.7 | 1.88299 / 40.7 | element 6 |
| 12 | 27.367 | 4.41 | air |  |
| 13 | 120.553 | 14.71 | 1.80517 / 25.4 | element 7 |
| 14 | -19.708 | 2 | 1.7725 / 49.6 | element 8 |
| 15 | 101.355 | 41.69 | air |  |
| 16 | 39.612 | 2 | 1.72915 / 54.7 | element 9 |
| 17 | 13.903 | 6.66 | 1.5927 / 35.3 | element 10 |
| 18 | 1081.697 | 5.4 | air |  |
| 19 | infinity | 6 | air | stop |
| 20 | -23.835 | 3 | 1.816 / 46.6 | element 11 |
| 21 | -70.108 | 0.2 | air |  |
| 22 | 59.437 | 11.58 | 1.51633 / 64.1 | element 12 |
| 23 | -28.56 | 0.12 | air |  |
| 24 | -134.046 | 1.3 | 1.88299 / 40.7 | element 13 |
| 25 | 33.259 | 8 | 1.497 / 81.5 | element 14 |
| 26 | -38.655 | 1 | air |  |
| 27 | 85.162 | 1.3 | 1.88299 / 40.7 | element 15 |
| 28 | 27.561 | 7.5 | 1.48749 / 70.2 | element 16 |
| 29 | -66.793 | 0.12 | air |  |
| 30 | 30.953 | 7 | 1.48749 / 70.2 | element 17 |
| 31 | -105.544 | 0 | air |  |
| 32 | infinity | 33 | 1.60859 / 46.4 |  |
| 33 | infinity | 13.2 | 1.5168 / 64.1 |  |
| 34 | infinity | 9.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 38.82 | mm | 0.155 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
