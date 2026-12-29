# Zoom lens, 16 elements, 7.26 to 74.752 mm, f/2.8 to 3.5

- lens: US6594087B2/example-24
- source: US6594087B2
- example: Example 24, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.26 to 74.752
- f_number: 2.8 to 3.5
- half_field_deg: 38.46 to 4.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements and 3
aspheric surfaces. The focal length is 7.26 to 74.752 mm at f/2.8 to 3.5, with a half field of 38.46
to 4.17 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.25999 | 2.8 | 38.46 | 1.60767 | 44.71134 | 17.18153 | 1.5 | 9.89355 | 4.61028 |
| 2 | 23.30005 | 3.5 | 13.17 | 32.04855 | 12.27559 | 8.38526 | 11.41739 | 6.80745 | 6.57526 |
| 3 | 74.75174 | 3.5 | 4.17 | 59.57895 | 2.02865 | 1.03922 | 21.29066 | 4.59258 | 6.26289 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.7222 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 76.5762 | 0.199 | air |  |
| 3 | 79.694 | 6.4626 | 1.497 / 81.54 | element 2 |
| 4 | -2955.9452 | 0.2 | air |  |
| 5 | 67.1272 | 5.0669 | 1.6968 / 55.53 | element 3 |
| 6 | 263.8928 | d6 | air |  |
| 7 | 380.2582 | 1.7 | 1.7725 / 49.6 | element 4 |
| 8 | 15.9616 | 8.7181 | air |  |
| 9 | -59.9828 | 1.5 | 1.6935 / 53.2 | element 5 |
| 10 | -301.9443 | 3.8167 | air | asphere |
| 11 | -20.5627 | 1.179 | 1.48749 / 70.23 | element 6 |
| 12 | -59.0207 | 5.1126 | 1.84666 / 23.78 | element 7 |
| 13 | -30.2745 | d13 | air |  |
| 14 | -15.4364 | 1.3 | 1.7725 / 49.6 | element 8 |
| 15 | -18.6107 | 1.1009 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 25.8357 | 5.4824 | 1.497 / 81.54 | element 9, asphere |
| 18 | -58.3524 | 1.9683 | air |  |
| 19 | 67.345 | 1.101 | 1.8061 / 40.92 | element 10 |
| 20 | 19.5738 | 5.122 | 1.497 / 81.54 | element 11 |
| 21 | -40.5031 | d21 | air |  |
| 22 | -94.9007 | 0.9 | 1.51633 / 64.14 | element 12 |
| 23 | 13.4666 | 3.4715 | 1.84666 / 23.78 | element 13 |
| 24 | 17.9806 | d24 | air |  |
| 25 | 20.761 | 4.5646 | 1.497 / 81.54 | element 14, asphere |
| 26 | -34.2142 | 0.15 | air |  |
| 27 | 513.7109 | 4.4703 | 1.618 / 63.33 | element 15 |
| 28 | -17.811 | 1 | 1.84666 / 23.78 | element 16 |
| 29 | -83.6823 | d29 | air |  |
| 30 | infinity | 16 | 1.51633 / 64.14 |  |
| 31 | infinity | 1 | air |  |
| 32 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 35 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.7426E-05 | -6.5228E-08 | 2.7392E-10 | -7.9412E-13 |
| 17 | 0 | -1.6148E-05 | 6.2346E-09 | -1.2987E-10 | 1.1435E-12 |
| 25 | 0 | -1.7043E-05 | -3.256E-08 | 2.8184E-10 | -1.6473E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.25999 | mm | 0.029 | printed | lens table of Example 24 in text.md |
| f_2 | focal length | position 2 | 23.30005 | mm | 0.0932 | printed | lens table of Example 24 in text.md |
| f_3 | focal length | position 3 | 74.75174 | mm | 0.299 | printed | lens table of Example 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
