# Miniature camera lens, 9 elements, 2.952 mm, f/2.28

- lens: US11966027B2/embodiment-2
- source: US11966027B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.952
- f_number: 2.28
- half_field_deg: 54.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 2.952 mm at f/2.28, with a
half field of 54.3 degrees.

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
- Half field: 54.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.768 | air | stop |
| 2 | -8.556 | 0.963 | 1.67 / 19.39 | 1 in the patent, element 1, asphere |
| 3 | 2.19 | 0.491 | air | 2 in the patent, asphere |
| 4 | 2.395 | 1.071 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 6.738 | 0.177 | air | 4 in the patent, asphere |
| 6 | -6.924 | 0.856 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | -4.464 | 0.26 | air | 6 in the patent, asphere |
| 8 | 8.255 | 0.307 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 25.803 | 0.04 | air | 8 in the patent, asphere |
| 10 | 15.797 | 0.348 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -4.137 | 0.391 | air | 10 in the patent, asphere |
| 12 | 8.435 | 0.25 | 1.67 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | 21.676 | 0.606 | air | 12 in the patent, asphere |
| 14 | -15.864 | 0.2 | 1.6359 / 23.82 | 13 in the patent, element 7, asphere |
| 15 | 4.384 | 0.043 | air | 14 in the patent, asphere |
| 16 | 9.036 | 1.079 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | -1.468 | 0.039 | air | 16 in the patent, asphere |
| 18 | 2.288 | 0.337 | 1.661 / 20.53 | 17 in the patent, element 9, asphere |
| 19 | 1.143 | 1.047 | air | 18 in the patent, asphere |
| 20 | infinity | 0.278 | 1.5168 / 64.2 | 19 in the patent |
| 21 | infinity | 1.211 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.53928 | 0.063566 | -0.028651 | 0.011246 | -0.0032997 | 0.0006876 | -9.7651e-05 | 8.9351e-06 | -4.7319e-07 | 1.0996e-08 |
| 3 | 1.0065 | 0.018115 | 0.25827 | -0.80531 | 1.357 | -1.4115 | 0.9279 | -0.37523 | 0.085276 | -0.0083598 |
| 4 | -3.0458 | 0.026612 | -0.08226 | 0.17987 | -0.25983 | 0.23716 | -0.13442 | 0.045003 | -0.0079848 | 0.00056122 |
| 5 | 11.165 | -0.025086 | 0.114 | -0.49424 | 1.3727 | -2.385 | 2.628 | -1.7982 | 0.69789 | -0.11712 |
| 6 | -95.564 | -0.011417 | 0.057055 | -0.16745 | 0.53174 | -1.0898 | 1.3739 | -1.054 | 0.45243 | -0.083357 |
| 7 | -93.115 | -0.057655 | 0.21096 | -0.34237 | 0.2565 | 0.3033 | -1.0052 | 1.0917 | -0.5618 | 0.11395 |
| 8 | 31.942 | 0.04618 | -0.14517 | 0.44335 | -1.1418 | 2.2718 | -3.0593 | 2.5046 | -1.1107 | 0.20229 |
| 9 | -10.188 | 0.059841 | -0.50774 | 1.4111 | -2.5408 | 4.0981 | -5.3011 | 4.355 | -1.9221 | 0.34472 |
| 10 | 91.745 | 0.072843 | -0.46416 | 1.1001 | -1.4098 | 1.5165 | -1.6486 | 1.3036 | -0.56031 | 0.096557 |
| 11 | 6.5452 | -0.070332 | 0.0084648 | -0.082789 | 0.44088 | -0.86167 | 0.97264 | -0.68021 | 0.26741 | -0.044111 |
| 12 | 7.8207 | -0.061615 | -0.10399 | 0.095826 | -0.0036997 | -0.012355 | -0.031622 | 0.036462 | -0.013592 | 0.0017805 |
| 13 | -87.971 | 0.040707 | -0.084662 | -0.018121 | 0.22346 | -0.31553 | 0.23027 | -0.098327 | 0.023484 | -0.00243 |
| 14 | -28.421 | -0.0027102 | -0.01711 | 0.020477 | 0.0063636 | -0.024529 | 0.018714 | -0.0069751 | 0.0013169 | -0.0001002 |
| 15 | 0.22406 | -0.037044 | 0.019684 | -0.062932 | 0.081351 | -0.054034 | 0.020803 | -0.0047068 | 0.00058222 | -3.0452e-05 |
| 16 | 16.308 | 0.0053906 | 0.025261 | -0.095191 | 0.10754 | -0.064712 | 0.023293 | -0.0050722 | 0.00062209 | -3.327e-05 |
| 17 | -1.5148 | -0.019169 | 0.16737 | -0.30002 | 0.28991 | -0.17319 | 0.065765 | -0.015459 | 0.002049 | -0.00011683 |
| 18 | -49.539 | -0.047892 | -0.0019095 | -0.017175 | 0.016292 | -0.0051801 | 9.9502e-05 | 0.00032652 | -7.5124e-05 | 5.3838e-06 |
| 19 | -6.7399 | -0.0078352 | -0.028728 | 0.020358 | -0.0073929 | 0.0016647 | -0.00023992 | 2.1583e-05 | -1.106e-06 | 2.4685e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.952 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 3.768 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
