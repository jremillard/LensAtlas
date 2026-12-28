# Camera lens, 13 elements, 16.48 mm, f/1.44

- lens: US10018811B2/example-2
- source: US10018811B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.48
- f_number: 1.44
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 16.48 mm at f/1.44, with a half field of
41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.1597 | 2.4333 | 1.80518 / 25.42 | element 1 |
| 2 | 17.4979 | 5.0163 | air |  |
| 3 | 41.2286 | 1.8 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 18.5501 | 9.2712 | air | asphere |
| 5 | -38.7431 | 1.3 | 1.603 / 65.44 | element 3 |
| 6 | 56.1485 | 0.4295 | air |  |
| 7 | 73.2421 | 7.468 | 2.001 / 29.13 | element 4 |
| 8 | -43.0083 | 1.389 | air |  |
| 9 | -28.2782 | 1.992 | 1.7725 / 49.6 | element 5 |
| 10 | -50.9966 | 0.13 | air |  |
| 11 | 36.6393 | 4.9872 | 1.883 / 40.76 | element 6 |
| 12 | -156.2709 | 5.9172 | air |  |
| 13 | 19.5658 | 3.9585 | 1.816 / 46.62 | element 7 |
| 14 | 153.9081 | 0.155 | air |  |
| 15 | 50.688 | 1.1157 | 1.95906 / 17.47 | element 8 |
| 16 | 16.3444 | 4.3298 | air |  |
| 17 | infinity | 3.3231 | air | stop |
| 18 | -16.2217 | 1.6 | 1.68893 / 31.08 | element 9, asphere |
| 19 | -68.9717 | 0.1 | air | asphere |
| 20 | 62.4614 | 5.1599 | 1.59282 / 68.62 | element 10 |
| 21 | -14.7097 | 1.3 | 1.51742 / 52.43 | element 11 |
| 22 | -21.1072 | 0.13 | air |  |
| 23 | -44.9529 | 2.1373 | 1.59282 / 68.62 | element 12 |
| 24 | -24.2268 | 1.5513 | air |  |
| 25 | -235.2125 | 2.1185 | 1.7725 / 49.6 | element 13 |
| 26 | -54.268 | 11.8 | air |  |
| 27 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 28 | infinity | 4.767 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 3.9367001 | 1.7600984E-05 | 1.2153834E-05 | 1.1346506E-05 | -1.2961465E-06 | -5.2491531E-08 | 1.2890037E-08 | -5.1270877E-10 |
| 4 | -0.11108613 | -1.4960903E-05 | 3.36941E-05 | 4.3109039E-06 | 1.5838869E-08 | -1.3390289E-07 | -3.8301951E-09 | 2.9600322E-09 |
| 18 | -0.967185091 | -4.3044569E-06 | 1.3482063E-05 | -4.9055349E-06 | 6.7727293E-07 | -1.4550044E-07 | -4.9898682E-09 | -4.1091887E-09 |
| 19 | -5.9716305 | -4.865979E-06 | 1.1129246E-04 | -6.6031513E-06 | 2.0912998E-06 | -5.7238633E-07 | 4.7721542E-08 | 1.0973671E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 7.2682435E-11 | -1.6921003E-11 | 1.8253279E-12 | -1.3548607E-13 | 7.2486407E-15 | -1.5983597E-16 | 5.824512E-18 |
| 4 | -1.6644945E-10 | -5.299077E-12 | -1.1572305E-13 | 9.2926253E-14 | -1.4620957E-15 | -4.3370282E-16 | 1.4405577E-17 |
| 18 | 1.1341131E-09 | 2.8953124E-10 | -4.929297E-11 | -5.9749304E-12 | 3.0935063E-13 | 1.9718966E-13 | -6.201739E-15 |
| 19 | 4.8202925E-10 | -1.3659866E-10 | 1.4266441E-11 | -3.5351373E-12 | 2.8150077E-13 | 3.6731264E-14 | -1.3833792E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -2.1004499E-18 | 1.9588723E-19 | -7.3492797E-21 | 1.0160485E-22 |
| 4 | 1.7975874E-18 | -1.7987334E-19 | 6.7003261E-21 | -9.5217456E-23 |
| 18 | -2.5786198E-15 | 1.0036902E-16 | 1.5002724E-17 | -8.4601376E-19 |
| 19 | -7.032938E-16 | 3.4999802E-17 | 3.2914102E-18 | -2.069456E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.48 | mm | 0.0659 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
