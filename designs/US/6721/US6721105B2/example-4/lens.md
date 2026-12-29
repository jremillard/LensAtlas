# Zoom lens, 13 elements, 9.167 to 69.068 mm, f/2.86 to 4.43

- lens: US6721105B2/example-4
- source: US6721105B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.167 to 69.068
- f_number: 2.86 to 4.43
- half_field_deg: 33.07 to 4.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and one
aspheric surface. The focal length is 9.167 to 69.068 mm at f/2.86 to 4.43, with a half field of
33.07 to 4.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.167 | 2.86 | 33.07 | 2 | 24.89272 | 9.14744 | 2.40978 | 1.501207 |
| 2 | 26.98 | 3.67 | 11.76 | 19.52429 | 9.92521 | 2.70979 | 15.81241 | 1.503041 |
| 3 | 69.068 | 4.43 | 4.64 | 32.34403 | 2.05 | 1.24286 | 24.76205 | 1.502345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.4799 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 48.6631 | 3.9748 | 1.72916 / 54.66 | element 2 |
| 3 | -456.9251 | 0.1 | air |  |
| 4 | 33.6174 | 2.9436 | 1.497 / 81.61 | element 3 |
| 5 | 71.473 | d5 | air |  |
| 6 | 110.5582 | 1.2 | 1.804 / 46.58 | element 4 |
| 7 | 9.4449 | 3.7507 | air |  |
| 8 | -47.0877 | 0.9 | 1.757 / 47.82 | element 5 |
| 9 | 13.7022 | 2.189 | 1.84666 / 23.78 | element 6 |
| 10 | 40.7557 | 0.3079 | air |  |
| 11 | 16.9759 | 1.6683 | 1.84666 / 23.78 | element 7 |
| 12 | 31.373 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 21.0685 | 2.9044 | 1.497 / 81.61 | element 8 |
| 15 | -27.0582 | 1.6547 | air |  |
| 16 | 12.8487 | 4.8132 | 1.7725 / 49.61 | element 9 |
| 17 | 71.7818 | 0.5823 | air |  |
| 18 | -36.6534 | 0.9 | 1.72151 / 29.23 | element 10 |
| 19 | 10.8184 | d19 | air |  |
| 20 | 20.0846 | 0.9 | 1.83481 / 42.72 | element 11 |
| 21 | 10.585 | 5.0778 | 1.5725 / 57.77 | element 12 |
| 22 | -36.494 | d22 | air |  |
| 23 | 20.7863 | 2.9816 | 1.58313 / 59.44 | element 13, asphere |
| 24 | 114.8135 | 3.47623 | air |  |
| 25 | infinity | 2.76 | 1.51633 / 64.22 |  |
| 26 | infinity | 2 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.22 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -2.936E-05 | 1.3409E-06 | -3.2351E-08 | 3.1365E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.167 | mm | 0.0367 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 26.98 | mm | 0.108 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 69.068 | mm | 0.276 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
