# Zoom lens, 18 elements, 6.1 to 14.6 mm, f/2.83

- lens: US5963377A/example-7
- source: US5963377A
- example: Example 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 14.6
- f_number: 2.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system for video shooting". It has
18 elements and 4 aspheric surfaces. The focal length is 6.1 to 14.6 mm at f/2.83. The table gives 3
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
| 1 | 6.1 | 2.83 | not given | 7.987 | 0.801 | 1.929 | 0.1 | 0.500042 |
| 2 | 10.7 | 2.83 | not given | 1.982 | 2.215 | 0.708 | 2.441 | 0.499225 |
| 3 | 14.6 | 2.83 | not given | 0.102 | 3.184 | 0.1 | 4.34 | 0.499495 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.552 | 0.787 | 1.58913 / 61.11 | element 1 |
| 2 | 139.748 | 0.1 | air |  |
| 3 | 10.614 | 0.3 | 1.713 / 53.94 | element 2 |
| 4 | 7.465 | 1.782 | air | asphere |
| 5 | -33.623 | 0.919 | 1.70154 / 41.15 | element 3 |
| 6 | -14.039 | 0.113 | air |  |
| 7 | -11.031 | 0.5 | 1.7725 / 49.62 | element 4 |
| 8 | 9.179 | 0.21 | air |  |
| 9 | 10.361 | 0.7 | 1.84666 / 23.83 | element 5 |
| 10 | 48.117 | d10 | air |  |
| 11 | infinity | 0.1 | air |  |
| 12 | 18.496 | 0.5 | 1.84666 / 23.82 | element 6 |
| 13 | 8.406 | 1.222 | 1.67 / 57.07 | element 7 |
| 14 | -20.334 | 0.1 | air |  |
| 15 | 10.373 | 0.5 | 1.84666 / 23.82 | element 8 |
| 16 | 6.672 | 1.041 | 1.6968 / 56.47 | element 9 |
| 17 | 42.664 | 0.1 | air |  |
| 18 | 8.498 | 0.741 | 1.691 / 54.75 | element 10 |
| 19 | 20.536 | d19 | air |  |
| 20 | infinity | 0.7 | air | stop |
| 21 | 65.843 | 0.76 | 1.7552 / 27.51 | element 11 |
| 22 | -6.562 | 0.629 | 1.60311 / 60.74 | element 12 |
| 23 | 6.958 | 0.68 | air |  |
| 24 | -7.402 | 0.3 | 1.618 / 63.39 | element 13 |
| 25 | -142.093 | d25 | air | asphere |
| 26 | 45.557 | 0.3 | 1.84666 / 23.82 | element 14 |
| 27 | 7.16 | 0.131 | air |  |
| 28 | 7.848 | 1.868 | 1.7725 / 49.77 | element 15 |
| 29 | -9.057 | 0.1 | air | asphere |
| 30 | 6.729 | 1.7 | 1.51742 / 52.15 | element 16 |
| 31 | -6.506 | 0.3 | 1.834 / 37.05 | element 17 |
| 32 | 40.916 | d32 | air |  |
| 33 | infinity | 4 | 1.5168 / 64.2 |  |
| 34 | infinity | 0.5 | air |  |
| 35 | infinity | 2 | 1.5168 / 64.2 | element 18 |
| 36 | -23 | d36 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.8478E-04 | -2.5479E-06 | -3.0428E-07 | 1.7274E-08 | -6.7789E-10 |
| 25 | 0 | -1.1317E-04 | 7.9756E-06 | 3.3989E-06 | -4.3611E-07 | 3.417E-08 |
| 29 | 0 | 1.7682E-04 | -9.4586E-06 | -6.5417E-07 | 2.2065E-08 | 1.3614E-09 |
| 36 | 0 | 9.6016E-03 | -1.034E-03 | 7.6919E-06 | 1.0775E-06 | 3.6429E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 14.6 | mm | 0.0584 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
