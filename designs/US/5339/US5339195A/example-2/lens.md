# Zoom lens, 10 elements, 36 to 68 mm, f/4.53 to 7

- lens: US5339195A/example-2
- source: US5339195A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.53 to 7
- half_field_deg: 30.96 to 17.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two unit zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 36 to 68 mm at f/4.53 to 7, with a half
field of 30.96 to 17.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d19 |
|---|---|---|---|---|---|
| 1 | 36 | 4.53 | 30.96 | 13.518 | 25.417465 |
| 2 | 49.5 | 5.57 | 23.57 | 7.429 | 34.243082 |
| 3 | 68 | 7 | 17.62 | 3.012 | 46.33566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 480.22 | 1.59 | 1.834 / 37.16 | element 1 |
| 2 | 17.453 | 2.64 | air |  |
| 3 | 89.603 | 1.51 | 1.72916 / 54.68 | element 2 |
| 4 | 42.116 | 1.13 | air |  |
| 5 | 24.114 | 2.56 | 1.84666 / 23.78 | element 3 |
| 6 | 72.59 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 36.923 | 3.52 | 1.51821 / 65.04 | element 4 |
| 9 | -17.83 | 1.5 | 1.834 / 37.16 | element 5 |
| 10 | -34.207 | 0.2 | air |  |
| 11 | 12.41 | 3.34 | 1.497 / 81.61 | element 6 |
| 12 | 63.59 | 1.88 | air |  |
| 13 | -35.05 | 1.5 | 1.834 / 37.16 | element 7 |
| 14 | 15.499 | 3.75 | 1.54814 / 45.78 | element 8 |
| 15 | -25.812 | 1.58 | air |  |
| 16 | 76.607 | 2.5 | 1.57501 / 41.49 | element 9 |
| 17 | -29.509 | 8.1 | air |  |
| 18 | -9.525 | 1.51 | 1.72916 / 54.68 | element 10 |
| 19 | -32.602 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.42 | mm | 0.102 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.24 | mm | 0.137 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.34 | mm | 0.185 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
