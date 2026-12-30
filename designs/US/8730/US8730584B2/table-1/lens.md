# Zoom lens, 20 elements, 71.4 to 196 mm, f/2.9

- lens: US8730584B2/table-1
- source: US8730584B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 2.9
- half_field_deg: 17.12 to 6.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with same and method for variable magnification using variable magnification
optical system". It has 20 elements with spherical surfaces only. The focal length is 71.4 to 196 mm
at f/2.9, with a half field of 17.12 to 6.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d21 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 2.9 | 17.118 | 2 | 29.816 | 6.617 | 17.113 | 58.116075 |
| 2 | 135 | 2.9 | 8.939 | 23.001 | 15.626 | 14.919 | 2 | 58.115606 |
| 3 | 196 | 2.9 | 6.137 | 30.816 | 2.943 | 19.787 | 2 | 58.116411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.2519 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 77.5141 | 9.5 | 1.49782 / 82.52 | element 2 |
| 3 | 461.0795 | 0.1 | air |  |
| 4 | 96.881 | 8 | 1.49782 / 82.52 | element 3 |
| 5 | -2446.3946 | 0.1 | air |  |
| 6 | 74.8396 | 8 | 1.603001 / 65.46 | element 4 |
| 7 | 635.5296 | d7 | air |  |
| 8 | 301.7367 | 2.2 | 1.834807 / 42.72 | element 5 |
| 9 | 35.0104 | 9.1179 | air |  |
| 10 | -83.605 | 2 | 1.48749 / 70.41 | element 6 |
| 11 | 42.3925 | 6 | 1.84666 / 23.78 | element 7 |
| 12 | 647.2222 | 4.5999 | air |  |
| 13 | -49.2733 | 2.2 | 1.603001 / 65.46 | element 8 |
| 14 | -2747.7138 | d14 | air |  |
| 15 | 350.7655 | 2 | 1.72825 / 28.46 | element 9 |
| 16 | 91.4253 | 6.5 | 1.603001 / 65.46 | element 10 |
| 17 | -94.5881 | 0.1 | air |  |
| 18 | 143.9361 | 5.5 | 1.603001 / 65.46 | element 11 |
| 19 | -132.9507 | d19 | air |  |
| 20 | -84.4304 | 2.5 | 1.754999 / 52.31 | element 12 |
| 21 | -211.8686 | d21 | air |  |
| 22 | infinity | 1 | air | stop |
| 23 | 44.5401 | 2 | 1.85026 / 32.35 | element 13 |
| 24 | 30.5381 | 9 | 1.603001 / 65.46 | element 14 |
| 25 | -8165.2768 | 25 | air |  |
| 26 | -197.5962 | 4 | 1.85026 / 32.35 | element 15 |
| 27 | -34.4924 | 2 | 1.729157 / 54.66 | element 16 |
| 28 | 47.2773 | 5 | air |  |
| 29 | 147.5802 | 2 | 1.85026 / 32.35 | element 17 |
| 30 | 52.0642 | 6 | 1.49782 / 82.52 | element 18 |
| 31 | -60.9696 | 0.1 | air |  |
| 32 | 37.8007 | 6 | 1.49782 / 82.52 | element 19 |
| 33 | 394.5473 | 5 | air |  |
| 34 | -47.6819 | 2 | 1.6393 / 44.88 | element 20 |
| 35 | -113.6656 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58.1163 | mm | 0.232 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.1163 | mm | 0.232 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.1163 | mm | 0.232 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
