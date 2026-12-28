# Telephoto lens, 23 elements, 86.53 mm, f/2.7

- lens: US9405107B2/example-2
- source: US9405107B2
- example: Example 2, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 23
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.53
- f_number: 2.7
- half_field_deg: 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
23 elements and one aspheric surface. The focal length is 86.53 mm at f/2.7, with a half field of
10.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 27.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.4272 | 3.2 | 1.8061 / 40.92 | element 1 |
| 2 | 80.0239 | 15 | 1.497 / 81.54 | element 2 |
| 3 | -823.3627 | 16.93 | air |  |
| 4 | 108.8743 | 3.2 | 1.80518 / 25.42 | element 3 |
| 5 | 78.412 | 12 | 1.497 / 81.54 | element 4 |
| 6 | 2771.2664 | 0.5 | air |  |
| 7 | 130.2209 | 6.41 | 1.497 / 81.54 | element 5 |
| 8 | 705.3472 | 7 | air |  |
| 9 | -141.3861 | 2.5 | 1.51633 / 64.14 | element 6, asphere |
| 10 | 83.3869 | 4.79 | air |  |
| 11 | -234.2289 | 4.11 | 1.80518 / 25.43 | element 7 |
| 12 | -84.8614 | 2.5 | 1.8061 / 40.92 | element 8 |
| 13 | -142.2027 | 2.38 | air |  |
| 14 | 790.3325 | 2 | 1.6968 / 55.53 | element 9 |
| 15 | 25.7309 | 5.69 | 1.80518 / 25.43 | element 10 |
| 16 | 73.8679 | 2.71 | air |  |
| 17 | -93.5415 | 1.7 | 1.804 / 46.58 | element 11 |
| 18 | 775.3039 | 1.7 | 1.80518 / 25.42 | element 12 |
| 19 | 113.6549 | 56.61 | air |  |
| 20 | 193.006 | 4.46 | 1.71299 / 53.87 | element 13 |
| 21 | -117.3332 | 0.2 | air |  |
| 22 | 53.3973 | 5.49 | 1.618 / 63.33 | element 14 |
| 23 | 419.9389 | 0.2 | air |  |
| 24 | 35.819 | 9 | 1.497 / 81.54 | element 15 |
| 25 | -365.2507 | 1.7 | 1.8 / 29.84 | element 16 |
| 26 | 41.7871 | 6.15 | air |  |
| 27 | infinity | 10.62 | air | stop |
| 28 | 161.035 | 3.16 | 1.8061 / 40.92 | element 17 |
| 29 | -1832.3813 | 1.5 | 1.80518 / 25.42 | element 18 |
| 30 | 37.5034 | 11.68 | air |  |
| 31 | 63.0027 | 8.05 | 1.84666 / 23.88 | element 19 |
| 32 | -39.0282 | 0.83 | air |  |
| 33 | -36.8004 | 1.5 | 1.804 / 46.58 | element 20 |
| 34 | 815.535 | 10.59 | air |  |
| 35 | 40.2061 | 6.34 | 1.497 / 81.54 | element 21 |
| 36 | -1859.0564 | 1.7 | 1.80518 / 25.42 | element 22 |
| 37 | 33.4339 | 6.31 | air |  |
| 38 | 35.6016 | 6.63 | 1.51633 / 64.14 | element 23 |
| 39 | -1155.031 | 28.41 | air |  |
| 40 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 41 | infinity | 5.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 9 | -51 | -1.9075808E-06 | 1.318655E-08 | 1.4137719E-09 | 2.6952829E-11 | -1.6964901E-12 | -4.6556068E-14 | -3.157132E-16 |

| surface | A11 | A12 |
|---|---|---|
| 9 | 1.5831165E-16 | -3.0952463E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.53 | mm | 0.346 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
