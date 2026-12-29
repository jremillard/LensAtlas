# Zoom lens, 11 elements, 39.1 to 145.5 mm, f/4.6 to 8

- lens: US5640276A/example-2
- source: US5640276A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 145.5
- f_number: 4.6 to 8
- half_field_deg: 28.92 to 8.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Four-unit zoom lens system having a high
zoom ratio". It has 11 elements and 3 aspheric surfaces. The focal length is 39.1 to 145.5 mm at
f/4.6 to 8, with a half field of 28.92 to 8.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.6 | 28.92 | 5 | 16.307 | 3.053 | 6.987635 |
| 2 | 75.5 | 6.1 | 15.965 | 19.933 | 6.037 | 9.42 | 24.069028 |
| 3 | 145.5 | 8 | 8.445 | 28.257 | 1.501 | 8.129 | 63.367928 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.394 | 2 | 1.80518 / 25.43 | element 1, asphere |
| 2 | 21.53 | 5 | 1.48749 / 70.2 | element 2 |
| 3 | 75.081 | d3 | air |  |
| 4 | -34.658 | 1.5 | 1.7725 / 49.66 | element 3 |
| 5 | 14.699 | 1.16 | air |  |
| 6 | 22.069 | 3 | 1.76182 / 26.52 | element 4 |
| 7 | -55.983 | 1.5 | air |  |
| 8 | infinity | 1.5 | air | stop |
| 9 | 63.591 | 3 | 1.51633 / 64.15 | element 5 |
| 10 | -22.788 | 1.32 | air | asphere |
| 11 | -20.907 | 1.5 | 1.7847 / 26.3 | element 6 |
| 12 | 49.572 | 5 | 1.51633 / 64.15 | element 7 |
| 13 | -15.8 | 0.2 | air |  |
| 14 | -74.219 | 3 | 1.51633 / 64.15 | element 8 |
| 15 | -18.573 | d15 | air |  |
| 16 | -78.402 | 4 | 1.80518 / 25.43 | element 9 |
| 17 | -23.033 | 1.88 | air |  |
| 18 | -18.324 | 1.8 | 1.7725 / 49.66 | element 10, asphere |
| 19 | 316.732 | d19 | air |  |
| 20 | -31.843 | 2 | 1.804 / 46.57 | element 11 |
| 21 | -436.239 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.0725E-08 | -2.4135E-10 | 2.5687E-12 | 0 |
| 10 | 0 | 4.825E-05 | 8.1447E-08 | -4.3664E-10 | 1.1008E-12 |
| 18 | 0 | 1.1855E-05 | 3.2106E-08 | -4.4419E-10 | 2.0139E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 75.5 | mm | 0.302 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.1 | mm | 0.0964 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 145.5 | mm | 0.582 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.4 | mm | 0.254 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
