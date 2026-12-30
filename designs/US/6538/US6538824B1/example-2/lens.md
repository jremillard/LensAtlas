# Zoom lens, 7 elements, 4.505 to 12.892 mm, f/2.54 to 4.5

- lens: US6538824B1/example-2
- source: US6538824B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.505 to 12.892
- f_number: 2.54 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
7 elements and 2 aspheric surfaces. The focal length is 4.505 to 12.892 mm at f/2.54 to 4.5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 |
|---|---|---|---|---|---|---|
| 1 | 4.505 | 2.5359 | not given | 13.05471 | 3.13949 | 1.2192 |
| 2 | 8.64043 | 3.4987 | not given | 4.91856 | 8.57782 | 1.199628 |
| 3 | 12.8915 | 4.5 | not given | 2 | 14.14762 | 1.173053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.1886 | 0.5 | 1.8061 / 40.92 | element 1 |
| 2 | 6.4891 | 0.2 | air |  |
| 3 | 8.8097 | 0.5 | 1.6935 / 53.21 | element 2, asphere |
| 4 | 5.1613 | 1.5167 | air |  |
| 5 | 7.8189 | 1.9968 | 1.84666 / 23.78 | element 3 |
| 6 | 22.4795 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.749 | 3.2514 | 1.834 / 37.16 | element 4 |
| 9 | -28.3433 | 0.5 | 1.84666 / 23.78 | element 5 |
| 10 | 4.4271 | 0.0037 | air |  |
| 11 | 3.8345 | 2.186 | 1.6935 / 53.21 | element 6 |
| 12 | 9.6822 | d12 | air | asphere |
| 13 | 28.5044 | 1.687 | 1.8061 / 40.92 | element 7 |
| 14 | -18.4888 | 0.5 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.1162E-04 | 1.4779E-05 | -6.237E-08 | 2.8762E-08 |
| 12 | 0 | 4.1399E-03 | 1.4041E-04 | 4.6776E-05 | -6.7224E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.505 | mm | 0.018 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.64043 | mm | 0.0346 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.8915 | mm | 0.0516 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
