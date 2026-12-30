# Camera lens, 9 elements, 85.01 mm, f/1.44

- lens: US8498063B2/embodiment-3
- source: US8498063B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.01
- f_number: 1.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 9
elements with spherical surfaces only. The focal length is 85.01 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.349 | 10.724 | 1.618 / 63.4 | element 1 |
| 2 | -608.043 | 0.1 | air |  |
| 3 | 46.634 | 7.814 | 1.8042 / 46.5 | element 2 |
| 4 | 131.372 | 3.844 | air |  |
| 5 | 1333.947 | 2.5 | 1.69895 / 30.1 | element 3 |
| 6 | 29.228 | 1.033 | air |  |
| 7 | 31.934 | 8.971 | 1.497 / 81.6 | element 4 |
| 8 | 379.949 | 3.293 | air |  |
| 9 | -2627.945 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | 35.241 | 13.842 | air |  |
| 11 | infinity | 3.914 | air | stop |
| 12 | -106.24 | 1.5 | 1.54814 / 45.8 | element 6 |
| 13 | 65.301 | 6.444 | air |  |
| 14 | 53.682 | 5.186 | 1.834 / 37.3 | element 7 |
| 15 | -69.758 | 9.302 | air |  |
| 16 | 52.744 | 4.5 | 1.8042 / 46.5 | element 8 |
| 17 | -145.715 | 1.587 | air |  |
| 18 | -57.992 | 1.3 | 1.84666 / 23.8 | element 9 |
| 19 | 100.508 | 18.613 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.517 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.01 | mm | 0.34 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
