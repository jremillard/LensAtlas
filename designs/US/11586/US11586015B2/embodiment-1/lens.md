# Camera lens, 6 elements, 2.935 mm, f/1.77

- lens: US11586015B2/embodiment-1
- source: US11586015B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.935
- f_number: 1.77
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
device comprising same". It has 6 elements and 11 aspheric surfaces. The focal length is 2.935 mm at
f/1.77, with a half field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.08 | air | stop |
| 2 | infinity | 0.25 | 1.65038 / 21.52 | 1 in the patent, element 1, asphere |
| 3 | 36.518 | 0.025 | air | 2 in the patent, asphere |
| 4 | 1.88 | 0.72947 | 1.5441 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | -2.1552 | 0.02 | air | 4 in the patent, asphere |
| 6 | 3.215 | 0.18 | 1.65038 / 21.52 | 5 in the patent, element 3, asphere |
| 7 | 1.2091 | 0.40019 | air | 6 in the patent, asphere |
| 8 | -100 | 0.28973 | 1.65038 / 21.52 | 7 in the patent, element 4, asphere |
| 9 | -24.6181 | 0.15931 | air | 8 in the patent, asphere |
| 10 | -3.5715 | 0.545 | 1.5348 / 55.71 | 9 in the patent, element 5 |
| 11 | -0.979 | 0.24997 | air | 10 in the patent, asphere |
| 12 | 3.0434 | 0.39012 | 1.5441 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.8054 | 0.3262 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.49999 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.15201 | -0.295618 | 3.667546 | -17.507979 | 49.858368 | -86.887113 | 90.82713 | -52.319427 | 12.755691 |
| 3 | 0 | -0.801904 | 4.040848 | -15.74523 | 45.026184 | -89.45631 | 120.414215 | -104.561342 | 52.766692 | -11.743754 |
| 4 | -8.710805 | -0.588696 | 4.035398 | -15.912294 | 42.808926 | -78.742584 | 96.550925 | -75.206307 | 33.568708 | -6.576702 |
| 5 | -60.741292 | -0.434831 | 0.62049 | -0.216093 | -2.200851 | 7.013876 | -11.024323 | 9.850996 | -4.75282 | 0.960809 |
| 6 | -7.983587 | -0.212419 | -1.230995 | 7.0393 | -18.586252 | 30.752132 | -33.05157 | 22.299761 | -8.534529 | 1.40941 |
| 7 | -6.745827 | -0.032776 | -0.190268 | 0.880698 | -0.600135 | -2.17356 | 5.808451 | -6.308927 | 3.358196 | -0.712967 |
| 8 | 225.406284 | -0.03804 | -0.126573 | 0.259696 | -0.396589 | 0.472446 | -0.203912 |  |  |  |
| 9 | 92.656417 | -0.073569 | -0.176189 | 0.993979 | -3.54489 | 7.449524 | -9.461351 | 7.249042 | -3.049947 | 0.536233 |
| 11 | -6.049507 | -0.378117 | 1.037453 | -2.328884 | 3.872309 | -4.199768 | 2.902997 | -1.241756 | 0.300667 | -0.0316 |
| 12 | 0.401606 | -0.30981 | 0.091516 | 0.138452 | -0.219011 | 0.148161 | -0.055931 | 0.012165 | -0.00143 | 7e-05 |
| 13 | -3.831134 | -0.205935 | 0.169506 | -0.097757 | 0.037479 | -0.009586 | 0.00159 | -0.000161 | 9e-06 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.935 | mm | 0.0117 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.08 in front of the first lens
  surface. It is surface 1 here, so every lens surface has a number that is higher by one than in
  the patent.
