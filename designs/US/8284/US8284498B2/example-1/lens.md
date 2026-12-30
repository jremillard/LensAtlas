# Zoom lens, 12 elements, 4.63 to 45.45 mm, f/1.85 to 2.88

- lens: US8284498B2/example-1
- source: US8284498B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 45.45
- f_number: 1.85 to 2.88
- half_field_deg: 34.5 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.63 to 45.45 mm at
f/1.85 to 2.88, with a half field of 34.5 to 4.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.09 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 1.85 | 34.5 | 1.01 | 22.93 | 6.4 | 4.6 | 5.87 |
| 2 | 20.22 | 2.61 | 8.95 | 16.1 | 7.84 | 2.56 | 4.42 | 9.88 |
| 3 | 45.45 | 2.88 | 4.01 | 21.46 | 2.48 | 2.25 | 6.33 | 8.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.041 | 1.35 | 1.84666 / 23.9 | element 1 |
| 2 | 27.668 | 6.05 | 1.60311 / 60.6 | element 2 |
| 3 | -440.882 | 0.18 | air |  |
| 4 | 24.922 | 3.45 | 1.6968 / 55.5 | element 3 |
| 5 | 74.134 | d5 | air |  |
| 6 | 147.266 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 7.285 | 2.97 | air |  |
| 8 | -111.952 | 0.6 | 1.8061 / 33.3 | element 5 |
| 9 | 29.523 | 1.22 | air |  |
| 10 | -25.404 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 40.496 | 0.27 | air |  |
| 12 | 20.278 | 1.94 | 1.92286 / 18.9 | element 7 |
| 13 | -54.086 | d13 | air |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 10.402 | 3.01 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -129.903 | 4.39 | air |  |
| 18 | 56.301 | 0.6 | 1.80518 / 25.4 | element 9 |
| 19 | 10.489 | 0.59 | air |  |
| 20 | 21.401 | 2.23 | 1.58313 / 59.4 | element 10, asphere |
| 21 | -36.073 | d21 | air |  |
| 22 | 13.79 | 3.07 | 1.6968 / 55.5 | element 11 |
| 23 | -22.255 | 1.1 | 1.84666 / 23.9 | element 12 |
| 24 | -236.089 | d24 | air |  |
| 25 | infinity | 0.19 | 1.544 / 60 |  |
| 26 | infinity | 0.26 | 1.544 / 60 |  |
| 27 | infinity | 0.8 | 1.514 / 70 |  |
| 28 | infinity | 0.19 | 1.544 / 60 |  |
| 29 | infinity | 1 | air |  |
| 30 | infinity | 0.5 | 1.49 / 70 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.866524 | -1.99723E-06 | 7.05266E-08 | 6.79053E-10 |
| 20 | -0.41077 | -2.43478E-05 | 1.73933E-08 | -1.14367E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.14 | mm | 0.0366 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 20.22 | mm | 0.0809 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.16 | mm | 0.0526 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 45.45 | mm | 0.182 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.56 | mm | 0.0462 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
