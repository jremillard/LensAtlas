# Zoom lens, 18 elements, 6.1 to 14.6 mm, f/2.87

- lens: US5963377A/example-6
- source: US5963377A
- example: Example 6, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 14.6
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system for video shooting". It has
18 elements and 3 aspheric surfaces. The focal length is 6.1 to 14.6 mm at f/2.87. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d19 | d25 | d32 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.1 | 2.87 | not given | 8.465 | 0.426 | 2.093 | 1.5 | 1.100655 |
| 2 | 10.7 | 2.87 | not given | 2.542 | 2.082 | 0.904 | 3.329 | 1.095987 |
| 3 | 14.6 | 2.87 | not given | 0.64 | 3.219 | 0.171 | 4.914 | 1.08981 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.634 | 1.15 | 1.58913 / 61.11 | element 1 |
| 2 | -43.128 | 0.043 | air |  |
| 3 | 19.757 | 0.384 | 1.713 / 53.94 | element 2 |
| 4 | 6.804 | 1.898 | air | asphere |
| 5 | -46.09 | 0.6 | 1.70154 / 41.15 | element 3 |
| 6 | -30.433 | 0.426 | air |  |
| 7 | -13.558 | 0.32 | 1.7725 / 49.62 | element 4 |
| 8 | 11.276 | 0.331 | air |  |
| 9 | 12.839 | 1.1 | 1.84666 / 23.83 | element 5 |
| 10 | 102.052 | d10 | air |  |
| 11 | infinity | 0.107 | air |  |
| 12 | 17.415 | 0.256 | 1.84666 / 23.82 | element 6 |
| 13 | 8.744 | 2 | 1.67 / 57.07 | element 7 |
| 14 | -21.322 | 0.032 | air |  |
| 15 | 11.405 | 0.256 | 1.84666 / 23.82 | element 8 |
| 16 | 7.416 | 1.5 | 1.6968 / 56.47 | element 9 |
| 17 | 34.819 | 0.032 | air |  |
| 18 | 9.18 | 1.2 | 1.691 / 54.75 | element 10 |
| 19 | 29.626 | d19 | air |  |
| 20 | infinity | 0.299 | air | stop |
| 21 | -231.114 | 0.682 | 1.7552 / 27.51 | element 11 |
| 22 | -6.563 | 0.243 | 1.60311 / 60.74 | element 12 |
| 23 | 8.031 | 0.981 | air |  |
| 24 | -5.487 | 0.213 | 1.618 / 63.39 | element 13 |
| 25 | -26.911 | d25 | air | asphere |
| 26 | 70.009 | 0.213 | 1.84666 / 23.82 | element 14 |
| 27 | 9.638 | 0.182 | air |  |
| 28 | 11.871 | 1.8 | 1.7725 / 49.77 | element 15 |
| 29 | -6.346 | 0.032 | air | asphere |
| 30 | 11.539 | 2.1 | 1.51742 / 52.15 | element 16 |
| 31 | -5.019 | 0.213 | 1.834 / 37.05 | element 17 |
| 32 | 4946.087 | d32 | air |  |
| 33 | infinity | 4 | 1.5168 / 64.2 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 2 | 1.5168 / 64.2 | element 18 |
| 36 | -22.222 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.0011E-04 | 3.1421E-06 | -2.4188E-07 | 1.0941E-08 | -2.7866E-10 |
| 25 | 0 | 2.6215E-05 | 1.1503E-05 | 2.9046E-06 | -4.9935E-07 | 4.0222E-08 |
| 29 | 0 | 1.1456E-04 | -7.1256E-06 | -3.5526E-07 | 9.1826E-08 | -9.1325E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 14.6 | mm | 0.0584 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
