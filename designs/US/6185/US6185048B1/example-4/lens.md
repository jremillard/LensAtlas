# Zoom lens, 8 elements, 5.5 to 15.95 mm, f/2.79 to 3.97

- lens: US6185048B1/example-4
- source: US6185048B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 15.95
- f_number: 2.79 to 3.97
- half_field_deg: 31.7 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 5.5 to 15.95 mm at f/2.79 to 3.97, with a half field of 31.7
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.79 | 31.7 | 1.089 | 8.404 | 5.452 | 2.363 | 6.292571 |
| 2 | 9.53 | 3.14 | 19.65 | 5.514 | 3.979 | 3.557 | 2.908 | 7.641792 |
| 3 | 15.95 | 3.97 | 12.05 | 8.193 | 1.3 | 0.936 | 3.253 | 9.918686 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3574 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.9375 | 0.349 | air |  |
| 3 | 17.7409 | 2.752 | 1.6968 / 55.53 | element 2 |
| 4 | -175.9537 | d4 | air |  |
| 5 | -99.9969 | 0.84 | 1.7725 / 49.6 | element 3 |
| 6 | 4.605 | 1.733 | air |  |
| 7 | 14.5468 | 1.76 | 1.80518 / 25.42 | element 4 |
| 8 | 60.0003 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 6.3631 | 2.3 | 1.58913 / 61.18 | element 5, asphere |
| 11 | -29.3771 | 0.15 | air |  |
| 12 | 12.3021 | 1.27 | 1.60311 / 60.64 | element 6 |
| 13 | 69.7876 | 0.65 | air |  |
| 14 | 11.6182 | 0.7 | 1.84666 / 23.78 | element 7 |
| 15 | 4.4105 | d15 | air |  |
| 16 | 15.0443 | 2.1 | 1.6968 / 55.53 | element 8 |
| 17 | -22.9162 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -6.006E-04 | -2.5355E-05 | 1.4947E-06 | -1.2788E-07 |
| 10 | -0.2184 | -6.237E-04 | -6.8746E-07 | 1.5135E-07 | 1.2164E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.53 | mm | 0.0381 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 15.95 | mm | 0.0638 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
