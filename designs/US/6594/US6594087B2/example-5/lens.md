# Camera lens, 16 elements, 7.26 to 74.752 mm, f/2.8 to 3.5

- lens: US6594087B2/example-5
- source: US6594087B2
- example: Example 5, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.26 to 74.752
- f_number: 2.8 to 3.5
- half_field_deg: 38.52 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements and 3
aspheric surfaces. The focal length is 7.26 to 74.752 mm at f/2.8 to 3.5, with a half field of 38.52
to 4.13 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 | d20 | d23 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.25999 | 2.8 | 38.52 | 1.04546 | 52.08237 | 19.8377 | 2.8551 | 4.36441 | 5.49442 |
| 2 | not given | not given | not given | 15.02846 | 29.21796 | 12.09302 | 5.90624 | 7.15116 | 7.40121 |
| 3 | 23.29997 | 3.5778 | 13.19 | 31.09889 | 16.44547 | 7.118 | 9.13593 | 6.72019 | 9.57751 |
| 4 | not given | not given | not given | 46.16763 | 7.46848 | 4.38285 | 11.32215 | 5.0631 | 11.78353 |
| 5 | 74.75182 | 3.5 | 4.13 | 59.30495 | 2.5 | 1.23876 | 15.45881 | 5.57919 | 10.27488 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.121 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 52.5351 | 0.0776 | air |  |
| 3 | 53.2073 | 6.8025 | 1.60311 / 60.64 | element 2 |
| 4 | 159.3705 | 0.2 | air |  |
| 5 | 65.8776 | 5.5331 | 1.60311 / 60.64 | element 3 |
| 6 | 303.8063 | d6 | air |  |
| 7 | 163.0022 | 1.5 | 1.7725 / 49.6 | element 4 |
| 8 | 17.9806 | 6.9388 | air |  |
| 9 | -95.4021 | 1.3643 | 1.7725 / 49.6 | element 5 |
| 10 | 31.9739 | 3.3248 | air |  |
| 11 | -83.4161 | 2.2162 | 1.68893 / 31.07 | element 6, asphere |
| 12 | -51.8821 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | 110.2656 | 0.15 | air |  |
| 14 | 52.7805 | 4.8751 | 1.68893 / 31.07 | element 8 |
| 15 | -44.3555 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 20.3453 | 4.8644 | 1.497 / 81.54 | element 9, asphere |
| 18 | -18.1397 | 0.1995 | air |  |
| 19 | -17.0247 | 0.9865 | 1.58144 / 40.75 | element 10 |
| 20 | -41.9737 | d20 | air |  |
| 21 | -34.787 | 1.6 | 1.84666 / 23.78 | element 11 |
| 22 | -15.234 | 0.9 | 1.51633 / 64.14 | element 12 |
| 23 | 20.701 | d23 | air |  |
| 24 | 21.6523 | 1.2 | 1.80518 / 25.42 | element 13 |
| 25 | 11.8448 | 5.105 | 1.497 / 81.54 | element 14 |
| 26 | 282.0413 | 0.15 | air |  |
| 27 | 18.6629 | 5.4207 | 1.497 / 81.54 | element 15 |
| 28 | -35.6003 | 0.15 | air | asphere |
| 29 | 45.1746 | 1.0526 | 1.80518 / 25.42 | element 16 |
| 30 | 26.6635 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 |  |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 7.1125E-06 | 2.0512E-08 | -5.1595E-11 |
| 17 | 0 | -1.5184E-05 | -2.3566E-08 | 3.436E-10 |
| 28 | 0 | 3.178E-05 | -9.9597E-08 | -5.2192E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.25999 | mm | 0.029 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23.29997 | mm | 0.0932 | printed | lens table of Example 5 in text.md |
| f_5 | focal length | position 5 | 74.75182 | mm | 0.299 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
