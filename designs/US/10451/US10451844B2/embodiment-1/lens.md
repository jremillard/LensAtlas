# Miniature camera lens, 6 elements, 4.066 mm, f/2.2

- lens: US10451844B2/embodiment-1
- source: US10451844B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.066
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.066 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.835 | 0.654 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 6.197 | 0.057 | air | asphere |
| 3 | 6.598 | 0.207 | 1.7174 / 29.52 | element 2, asphere |
| 4 | 3.503 | 0.321 | air | asphere |
| 5 | -32.21 | 0.427 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -3.83 | 0.338 | air | asphere |
| 7 | -5.774 | 0.16 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -7.392 | 0.357 | air | asphere |
| 9 | 3.063 | 0.425 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -58.242 | 0.799 | air | asphere |
| 11 | -1.327 | 0.2 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -8.352 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2051 | 1.077E-02 | -3.2823E-03 | -4.8997E-03 | 1.2356E-02 | -6.2523E-03 | 2.3256E-03 | -8.9257E-03 |
| 2 | 18.104 | -1.3645E-01 | 1.0962E-01 | -2.8114E-02 | -3.1602E-02 | 9.0065E-03 | 4.5362E-03 | -7.9486E-03 |
| 3 | 21.182 | -1.6076E-01 | 1.6563E-01 | -6.1395E-02 | -2.281E-02 | 1.1317E-02 | 1.177E-02 | -6.7407E-03 |
| 4 | 5.596 | -4.8387E-02 | 8.4079E-02 | -2.5856E-02 | 1.233E-02 | -4.017E-02 | 4.0388E-02 | -1.1693E-02 |
| 5 | 0 | -6.1164E-02 | 1.0476E-03 | 2.2355E-03 | -9.1614E-03 | 2.5589E-02 | -2.9317E-02 | 1.2999E-02 |
| 6 | 1.8063 | -7.2456E-02 | -1.2552E-02 | 4.8411E-03 | 2.3523E-03 | -1.4071E-02 | 9.3377E-03 | -1.208E-03 |
| 7 | -37.228 | -1.2447E-01 | 7.0311E-02 | -1.4152E-02 | -1.3223E-04 | 2.5235E-03 | -1.2649E-03 | 1.6684E-04 |
| 8 | -4.0895 | -1.2171E-01 | 6.0984E-02 | -7.7555E-04 | -2.0909E-03 | -3.2548E-04 | 1.1049E-04 | -1.644E-06 |
| 9 | -0.94404 | -5.9765E-02 | -4.9333E-04 | -6.2566E-04 | -9.6562E-04 | 5.855E-04 | -1.8807E-04 | 2.5175E-05 |
| 10 | -11490 | 3.1792E-02 | -3.2028E-02 | 8.9943E-03 | -1.5493E-03 | 1.7851E-04 | -1.5767E-05 | 8.8831E-07 |
| 11 | -1.711 | 2.2112E-02 | -1.57E-02 | 5.8176E-03 | -9.9001E-04 | 8.9741E-05 | -4.2108E-06 | 8.711E-08 |
| 12 | -198.49 | 4.6393E-03 | -8.4056E-03 | 2.6426E-03 | -5.1203E-04 | 5.2735E-05 | -2.6549E-06 | 5.9377E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.066 | mm | 0.0163 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
