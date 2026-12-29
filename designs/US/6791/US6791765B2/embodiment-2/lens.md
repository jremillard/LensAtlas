# Camera lens, 18 elements, 5.1 mm, f/1.55

- lens: US6791765B2/embodiment-2
- source: US6791765B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: 1.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus wide-angle lens". It has
18 elements with spherical surfaces only. The focal length is 5.1 mm at f/1.55.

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
| 1 | 65.431 | 2 | 1.88299 / 40.7 | element 1 |
| 2 | 28.335 | 10.19 | air |  |
| 3 | 84.69 | 1.9 | 1.816 / 46.6 | element 2 |
| 4 | 35.834 | 8.69 | air |  |
| 5 | -354.748 | 1.8 | 1.816 / 46.6 | element 3 |
| 6 | 83.241 | 2.2 | air |  |
| 7 | 110.758 | 10.77 | 1.68893 / 31.1 | element 4 |
| 8 | -45.664 | 1.75 | air |  |
| 9 | 246.532 | 20.21 | 1.45 / 66.9 | element 5 |
| 10 | -37.692 | 0.12 | air |  |
| 11 | 1542.514 | 1.7 | 1.86645 / 40.4 | element 6 |
| 12 | 21.522 | 3.58 | air |  |
| 13 | 59.891 | 12.01 | 1.75942 / 27.1 | element 7 |
| 14 | -92.732 | 2 | 1.63614 / 59.7 | element 8 |
| 15 | 24.463 | 25.84 | air |  |
| 16 | 97.604 | 11.28 | 1.72915 / 54.7 | element 9 |
| 17 | 16.858 | 5.88 | 1.5927 / 35.3 | element 10 |
| 18 | -186.354 | 5.4 | air |  |
| 19 | infinity | 4 | air | stop |
| 20 | infinity | 4 | 1.59551 / 39.2 | element 11 |
| 21 | -23.664 | 2 | 1.58913 / 61.1 | element 12 |
| 22 | infinity | 11.65 | air |  |
| 23 | 53.344 | 7.17 | 1.48749 / 70.2 | element 13 |
| 24 | -36.579 | 1 | air |  |
| 25 | -76.885 | 2 | 1.88299 / 40.7 | element 14 |
| 26 | 33.714 | 8 | 1.497 / 81.5 | element 15 |
| 27 | -48.224 | 1 | air |  |
| 28 | 92.851 | 2 | 1.88299 / 40.7 | element 16 |
| 29 | 28.806 | 7 | 1.497 / 81.5 | element 17 |
| 30 | -74.97 | 0.12 | air |  |
| 31 | 31.041 | 7.5 | 1.48749 / 70.2 | element 18 |
| 32 | -93.158 | 0 | air |  |
| 33 | infinity | 33 | 1.60859 / 46.4 |  |
| 34 | infinity | 13.2 | 1.5168 / 64.1 |  |
| 35 | infinity | 9.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 38.82 | mm | 0.155 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
