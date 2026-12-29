# Zoom lens, 14 elements, 9.099 to 35.998 mm, f/2.01 to 2.48

- lens: US6414799B1/example-3
- source: US6414799B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.099 to 35.998
- f_number: 2.01 to 2.48
- half_field_deg: 34.2 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 9.099 to 35.998 mm at
f/2.01 to 2.48, with a half field of 34.2 to 9.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.099 | 2.008 | 34.2 | 1.006 | 28.95 | 12.005 | 7.213 | 1.5 | 1.287503 |
| 2 | 18.1 | 2.065 | 17.9 | 18.105 | 11.85 | 9.317 | 7.088 | 4.313 | 1.284366 |
| 3 | 35.998 | 2.481 | 9.3 | 28.36 | 1.597 | 1.499 | 10.629 | 8.589 | 1.288577 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.1213 | 2.5 | 1.84666 | element 1 |
| 2 | 45.292 | 7.6976 | 1.618 / 63.33 | element 2 |
| 3 | 200 | 0.15 | air |  |
| 4 | 53.6322 | 5.1636 | 1.7725 / 49.6 | element 3 |
| 5 | 160.3763 | d5 | air |  |
| 6 | 86.4469 | 1.8938 | 1.7725 / 49.6 | element 4 |
| 7 | 12.9947 | 6.5582 | air |  |
| 8 | -633.9388 | 1.3849 | 1.84666 / 23.78 | element 5 |
| 9 | 53.5036 | 3.0086 | air |  |
| 10 | -70.1852 | 1.3 | 1.48749 / 70.21 | element 6 |
| 11 | 19.4251 | 4.0971 | 1.80518 / 25.42 | element 7 |
| 12 | 567.6091 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 35.5332 | 2.9155 | 1.84666 / 23.78 | element 8 |
| 15 | 149.5334 | 1.9951 | air |  |
| 16 | 23.1874 | 3.254 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -136.579 | 0.1509 | air |  |
| 18 | 54.2006 | 1.1258 | 1.80518 / 25.42 | element 10 |
| 19 | 17.211 | d19 | air |  |
| 20 | -12.6096 | 1.1 | 1.80518 / 25.42 | element 11 |
| 21 | -55.3792 | 3.16 | 1.618 / 63.33 | element 12 |
| 22 | -15.6001 | 0.15 | air |  |
| 23 | 74.9447 | 3.2661 | 1.618 / 63.33 | element 13 |
| 24 | -30.4739 | 0.15 | air |  |
| 25 | 124.0475 | 2.5117 | 1.6935 / 53.2 | element 14 |
| 26 | -68.04 | d26 | air | asphere |
| 27 | infinity | 24 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 1.57 | 1.54771 / 62.84 |  |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.8 | 1.523 / 55 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.3659E-05 | -5.3156E-09 | -2.4548E-11 | 2.2544E-12 |
| 26 | 0 | 6.6763E-06 | 3.7977E-08 | -4.9995E-10 | 2.3437E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.099 | mm | 0.0364 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 18.1 | mm | 0.0724 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 35.998 | mm | 0.144 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
