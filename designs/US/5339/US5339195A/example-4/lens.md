# Zoom lens, 9 elements, 36 to 68 mm, f/4.41 to 7

- lens: US5339195A/example-4
- source: US5339195A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.41 to 7
- half_field_deg: 30.96 to 17.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two unit zoom lens system". It has 9
elements and one aspheric surface. The focal length is 36 to 68 mm at f/4.41 to 7, with a half field
of 30.96 to 17.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 4.41 | 30.96 | 11.429 | 23.410002 |
| 2 | 49.5 | 5.5 | 23.57 | 5.97 | 32.185736 |
| 3 | 68 | 7 | 17.62 | 2.01 | 44.210366 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4088.544 | 1.54 | 1.7725 / 49.66 | element 1 |
| 2 | 18.404 | 3.01 | air |  |
| 3 | 43.795 | 1.5 | 1.72916 / 54.68 | element 2 |
| 4 | 25.348 | 1.6 | air |  |
| 5 | 21.992 | 2.5 | 1.80518 / 25.43 | element 3 |
| 6 | 53.276 | d6 | air |  |
| 7 | 18.995 | 4.74 | 1.51633 / 64.15 | element 4 |
| 8 | -19.372 | 1.5 | 1.80518 / 25.43 | element 5 |
| 9 | -68.249 | 0.7 | air |  |
| 10 | infinity | 0.7 | air | stop |
| 11 | 14.283 | 3.96 | 1.5231 / 50.84 | element 6 |
| 12 | -37.333 | 0.86 | air |  |
| 13 | -32.023 | 2.49 | 1.834 / 37.16 | element 7 |
| 14 | 26.263 | 2.67 | air |  |
| 15 | 26.479 | 3.03 | 1.60342 / 38.01 | element 8 |
| 16 | -34.097 | 8.1 | air | asphere |
| 17 | -9.377 | 1.56 | 1.72916 / 54.68 | element 9 |
| 18 | -23.808 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 3.3367E-05 | 6.737E-08 | -1.2555E-09 | -5.7413E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.41 | mm | 0.0936 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.19 | mm | 0.129 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.21 | mm | 0.177 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
