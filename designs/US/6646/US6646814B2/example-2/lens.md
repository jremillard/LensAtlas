# Zoom lens, 14 elements, 9.15 to 35.557 mm, f/2 to 2.37

- lens: US6646814B2/example-2
- source: US6646814B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.15 to 35.557
- f_number: 2 to 2.37
- half_field_deg: 34.2 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 9.15 to 35.557 mm at f/2
to 2.37, with a half field of 34.2 to 9.3 degrees. The table gives 3 positions.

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
| 1 | 9.15 | 2.004 | 34.2 | 1 | 26.727 | 8.926 | 7.315 | 1.7 | 1.150243 |
| 2 | 18.2 | 2.092 | 17.8 | 15.319 | 12.42 | 6.259 | 7.49 | 4.185 | 1.138753 |
| 3 | 35.557 | 2.37 | 9.3 | 24.716 | 2.996 | 1.5 | 9.724 | 6.718 | 1.13376 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.0125 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 44.3193 | 8.3442 | 1.618 / 63.33 | element 2 |
| 3 | 328.6587 | 0.15 | air |  |
| 4 | 42.6643 | 6.1864 | 1.7725 / 49.6 | element 3 |
| 5 | 143.0811 | d5 | air |  |
| 6 | 100.6 | 1.8 | 1.7725 / 49.6 | element 4 |
| 7 | 12.1553 | 6.6743 | air |  |
| 8 | 341.4398 | 1.9748 | 1.84666 / 23.78 | element 5 |
| 9 | 41.429 | 1.9964 | air |  |
| 10 | -94.034 | 1.4 | 1.48749 / 70.23 | element 6 |
| 11 | 16.5906 | 4.4572 | 1.80518 / 25.42 | element 7 |
| 12 | 161.9209 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 36.7198 | 2.6818 | 1.84666 / 23.78 | element 8 |
| 15 | -85.9268 | 0.1868 | air |  |
| 16 | 42.6236 | 2.5522 | 1.6935 / 53.22 | element 9, asphere |
| 17 | -95.6892 | 0.1 | air |  |
| 18 | -669.3908 | 1 | 1.77922 / 26.17 | element 10 |
| 19 | 27.874 | d19 | air |  |
| 20 | -14.5037 | 1 | 1.80518 / 25.42 | element 11 |
| 21 | 44.2454 | 3.8729 | 1.618 / 63.33 | element 12 |
| 22 | -25.8216 | 0.1 | air |  |
| 23 | 76.0994 | 4.1032 | 1.618 / 63.33 | element 13 |
| 24 | -25.8258 | 0.1 | air |  |
| 25 | 161.0207 | 3.3312 | 1.6935 / 53.2 | element 14 |
| 26 | -33.5898 | d26 | air | asphere |
| 27 | infinity | 24 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 1.57 | 1.54771 / 62.84 |  |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.8 | 1.523 / 55 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.0199E-05 | 4.9619E-08 | -2.0009E-09 | 2.8851E-11 |
| 26 | 0 | 1.6728E-05 | 3.4245E-09 | 5.9269E-11 | -9.6705E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.15 | mm | 0.0366 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 18.2 | mm | 0.0728 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 35.557 | mm | 0.142 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
