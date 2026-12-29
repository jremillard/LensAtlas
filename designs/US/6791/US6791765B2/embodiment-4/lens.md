# Camera lens, 16 elements, 5.1 mm, f/1.6

- lens: US6791765B2/embodiment-4
- source: US6791765B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: 1.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus wide-angle lens". It has
16 elements with spherical surfaces only. The focal length is 5.1 mm at f/1.6.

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
| 1 | 51.631 | 2 | 1.88299 / 40.7 | element 1 |
| 2 | 27.76 | 8.7 | air |  |
| 3 | 49.26 | 1.9 | 1.816 / 46.6 | element 2 |
| 4 | 30.557 | 6.37 | air |  |
| 5 | 74.057 | 1.8 | 1.816 / 46.6 | element 3 |
| 6 | 37.052 | 6.82 | air |  |
| 7 | 235.435 | 9.61 | 1.48749 / 70.2 | element 4 |
| 8 | -40.203 | 2.05 | air |  |
| 9 | 203.085 | 14.45 | 1.48749 / 70.2 | element 5 |
| 10 | -35.532 | 0.12 | air |  |
| 11 | -86.641 | 1.7 | 1.88299 / 40.7 | element 6 |
| 12 | 25.267 | 5.07 | air |  |
| 13 | 101.753 | 16.08 | 1.7215 / 29.2 | element 7 |
| 14 | -19.721 | 2 | 1.497 / 81.5 | element 8 |
| 15 | 23.119 | 32.69 | air |  |
| 16 | 136.138 | 1.96 | 1.72915 / 54.7 | element 9 |
| 17 | 16.985 | 6.14 | 1.5927 / 35.3 | element 10 |
| 18 | -94.538 | 5.4 | air |  |
| 19 | infinity | 23.86 | air | stop |
| 20 | 211.813 | 9 | 1.48749 / 70.2 | element 11 |
| 21 | -32.152 | 1 | air |  |
| 22 | -92.782 | 2 | 1.88299 / 40.7 | element 12 |
| 23 | 37.256 | 8 | 1.497 / 81.5 | element 13 |
| 24 | -53.375 | 1 | air |  |
| 25 | 93.692 | 2 | 1.88299 / 40.7 | element 14 |
| 26 | 32.504 | 7 | 1.497 / 81.5 | element 15 |
| 27 | -74.126 | 0.12 | air |  |
| 28 | 30.818 | 6.5 | 1.48749 / 70.2 | element 16 |
| 29 | -127.097 | 0 | air |  |
| 30 | infinity | 33 | 1.60859 / 46.4 |  |
| 31 | infinity | 13.2 | 1.5168 / 64.1 |  |
| 32 | infinity | 9.61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 38.82 | mm | 0.155 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
