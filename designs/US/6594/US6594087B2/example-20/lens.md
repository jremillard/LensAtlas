# Zoom lens, 15 elements, 7.162 to 50.047 mm, f/2.03 to 2.82

- lens: US6594087B2/example-20
- source: US6594087B2
- example: Example 20, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.162 to 50.047
- f_number: 2.03 to 2.82
- half_field_deg: 38.34 to 6.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 15 elements and 3
aspheric surfaces. The focal length is 7.162 to 50.047 mm at f/2.03 to 2.82, with a half field of
38.34 to 6.16 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d18 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.16206 | 2.029 | 38.34 | 1.375 | 49.9878 | 20.7415 | 2.75692 | 7.73772 | 2.75 |
| 2 | 18.83631 | 2.3673 | 15.98 | 20.39279 | 14.95968 | 12.47266 | 5.61404 | 5.38351 | 9.9048 |
| 3 | 50.04733 | 2.8226 | 6.16 | 42.36136 | 7.89768 | 4.81483 | 10.58915 | 6.87877 | 11.70852 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.9824 | 1.7875 | 1.84666 / 23.78 | element 1 |
| 2 | 61.8424 | 11 | 1.618 / 63.33 | element 2 |
| 3 | -600.953 | 0.275 | air |  |
| 4 | 47.5178 | 6.1875 | 1.6968 / 55.53 | element 3 |
| 5 | 121.5999 | d5 | air |  |
| 6 | 119.2914 | 1.375 | 1.8061 / 40.92 | element 4 |
| 7 | 13.2227 | 8.25 | air | asphere |
| 8 | -32.471 | 1.65 | 1.834 / 37.16 | element 5 |
| 9 | 39.0123 | 1.375 | air |  |
| 10 | 165.6443 | 1.375 | 1.57501 / 41.5 | element 6 |
| 11 | 20.0406 | 7.15 | 1.7552 / 27.51 | element 7 |
| 12 | -48.8507 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 30.8548 | 3.4375 | 1.80518 / 25.42 | element 8 |
| 15 | -89.0085 | 0.2062 | air |  |
| 16 | 38.9337 | 4.4 | 1.8061 / 40.92 | element 9, asphere |
| 17 | -94.3851 | 1.375 | 1.84666 / 23.78 | element 10 |
| 18 | 32.5308 | d18 | air |  |
| 19 | -57.6645 | 2.75 | 1.7725 / 49.6 | element 11 |
| 20 | -47.1601 | 1.375 | 1.60342 / 38.03 | element 12 |
| 21 | 30.6668 | d21 | air |  |
| 22 | -228.3337 | 1.375 | 1.84666 / 23.78 | element 13 |
| 23 | 19.0716 | 6.1875 | 1.497 / 81.54 | element 14 |
| 24 | -31.2823 | 0.2062 | air | asphere |
| 25 | 36.1622 | 6.1875 | 1.6935 / 53.21 | element 15 |
| 26 | -35.8359 | d26 | air |  |
| 27 | infinity | 23.375 | 1.51633 / 64.14 |  |
| 28 | infinity | 1.375 | air |  |
| 29 | infinity | 2.2 | 1.54771 / 62.84 |  |
| 30 | infinity | 1.375 | air |  |
| 31 | infinity | 1.0313 | 1.523 / 55 |  |
| 32 | infinity | 3.2377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.0811E-05 | -9.3584E-10 | -9.2039E-10 | 0 |
| 16 | 0 | -9.0277E-06 | 2.1013E-08 | -5.4554E-10 | 2.6012E-12 |
| 24 | 0 | -1.8657E-06 | 2.3003E-08 | -5.0119E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.16206 | mm | 0.0286 | printed | lens table of Example 20 in text.md |
| f_2 | focal length | position 2 | 18.83631 | mm | 0.0753 | printed | lens table of Example 20 in text.md |
| f_3 | focal length | position 3 | 50.04733 | mm | 0.2 | printed | lens table of Example 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
