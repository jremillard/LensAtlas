# Camera lens, 15 elements, 8.252 mm, f/1.44

- lens: US9612425B2/table-1
- source: US9612425B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.252
- f_number: 1.44
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Rear attachment lens". It has 15 elements
with spherical surfaces only. The focal length is 8.252 mm at f/1.44, with a half field of 34.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.21169 | 2.02 | 1.83481 / 42.71 | element 1 |
| 2 | 25.3815 | 5.87 | air |  |
| 3 | 71.17674 | 1.91 | 1.804 / 46.57 | element 2 |
| 4 | 33.7861 | 4.15 | air |  |
| 5 | infinity | 1.81 | 1.8061 / 40.92 | element 3 |
| 6 | 67.24063 | 5 | air |  |
| 7 | -59.16379 | 4.29 | 1.8044 / 39.59 | element 4 |
| 8 | -32.05528 | 7.87 | air |  |
| 9 | -255.60099 | 1.71 | 1.497 / 81.54 | element 5 |
| 10 | 33.10749 | 5.17 | air |  |
| 11 | 606.15871 | 9.06 | 1.54814 / 45.79 | element 6 |
| 12 | -15.975 | 1.51 | 1.497 / 81.54 | element 7 |
| 13 | -59.19645 | 31.51 | air |  |
| 14 | -35.76696 | 1.5 | 1.83481 / 42.71 | element 8 |
| 15 | 20.66 | 6.18 | 1.6727 / 32.1 | element 9 |
| 16 | -43.39848 | 4.51 | air |  |
| 17 | infinity | 22.7 | air | stop |
| 18 | 95.57082 | 6.98 | 1.48749 / 70.23 | element 10 |
| 19 | -39.89468 | 0.51 | air |  |
| 20 | 972.70363 | 1.9 | 1.883 / 40.76 | element 11 |
| 21 | 34.685 | 6.83 | 1.497 / 81.54 | element 12 |
| 22 | -112.04784 | 0.5 | air |  |
| 23 | 69.69803 | 1.9 | 1.883 / 40.76 | element 13 |
| 24 | 38.24 | 6 | 1.497 / 81.54 | element 14 |
| 25 | -121.26988 | 0.12 | air |  |
| 26 | 36.51943 | 5.92 | 1.497 / 81.54 | element 15 |
| 27 | -174.02247 | 5 | air |  |
| 28 | infinity | 33 | 1.60859 / 46.44 |  |
| 29 | infinity | 13.2 | 1.5168 / 64.17 |  |
| 30 | infinity | 5.535 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.252 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 39.753 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.9 deg | 5.6 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
