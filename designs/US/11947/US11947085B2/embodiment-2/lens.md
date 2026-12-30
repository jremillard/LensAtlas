# Miniature camera lens, 9 elements, 2.285 mm, f/1.8

- lens: US11947085B2/embodiment-2
- source: US11947085B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.285
- f_number: 1.8
- half_field_deg: 61.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 2.285 mm at f/1.8, with a
half field of 61.36 degrees.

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
- Half field: 61.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -2.458 | air | stop |
| 2 | -4.327 | 1.114 | 1.5444 / 56.43 | 1 in the patent, element 1, asphere |
| 3 | 1.259 | 0.05 | air | 2 in the patent, asphere |
| 4 | 1.146 | 0.512 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 2.255 | 0.722 | air | 4 in the patent, asphere |
| 6 | 4.074 | 0.745 | 1.5444 / 56.43 | 5 in the patent, element 3, asphere |
| 7 | -4.596 | 0.1 | air | 6 in the patent, asphere |
| 8 | -26.14 | 0.504 | 1.5444 / 56.43 | 7 in the patent, element 4, asphere |
| 9 | -3.544 | 0.05 | air | 8 in the patent, asphere |
| 10 | -4.191 | 0.43 | 1.5444 / 56.43 | 9 in the patent, element 5, asphere |
| 11 | -3.823 | 0.05 | air | 10 in the patent, asphere |
| 12 | 3.184 | 0.34 | 1.68 / 18.4 | 11 in the patent, element 6, asphere |
| 13 | 2.732 | 0.148 | air | 12 in the patent, asphere |
| 14 | 28.878 | 0.614 | 1.5444 / 56.43 | 13 in the patent, element 7, asphere |
| 15 | 4.423 | 0.309 | air | 14 in the patent, asphere |
| 16 | 4.859 | 0.783 | 1.5444 / 56.43 | 15 in the patent, element 8, asphere |
| 17 | -1.437 | 0.05 | air | 16 in the patent, asphere |
| 18 | 1.854 | 0.501 | 1.6032 / 28.29 | 17 in the patent, element 9, asphere |
| 19 | 0.855 | 0.852 | air | 18 in the patent, asphere |
| 20 | infinity | 0.298 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.302 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -18.383 | 0.035009 | -0.010959 | 0.0027671 | -0.00051256 | 6.7845e-05 | -6.1542e-06 | 3.6167e-07 | -1.2395e-08 | 1.8882e-10 |
| 3 | -8.2042 | -0.66894 | 2.4139 | -4.4732 | 5.53 | -4.5952 | 2.5039 | -0.8529 | 0.16435 | -0.013666 |
| 4 | -1.8603 | -0.87839 | 2.495 | -3.823 | 3.5544 | -1.5552 | -0.26549 | 0.6412 | -0.27374 | 0.03969 |
| 5 | 2.0109 | -0.14069 | 0.88865 | -2.2737 | 4.1632 | -4.7141 | 3.0096 | -0.80677 |  |  |
| 6 | -8.0767 | 0.011989 | -0.0029297 | -0.01813 | 0.012558 | -0.011872 |  |  |  |  |
| 7 | 3.4009 | -0.034222 | -0.081502 | 0.19369 | -0.2341 | 0.12571 | -0.027275 |  |  |  |
| 8 | -9.9895 | -0.01994 | -0.090885 | 0.18602 | -0.17357 | 0.078437 | -0.012601 |  |  |  |
| 9 | 4.9512 | -0.061832 | -0.28299 | 0.65649 | -0.73025 | 0.52238 | -0.20652 | 0.033227 |  |  |
| 10 | -8.3013 | -0.045243 | -0.29549 | 0.94861 | -1.6064 | 1.6202 | -0.92684 | 0.27882 | -0.034561 |  |
| 11 | 3.0775 | -0.44403 | 1.2736 | -1.6464 | 1.1175 | -0.43505 | 0.098626 | -0.01057 |  |  |
| 12 | -9.999 | -0.54688 | 1.1881 | -1.9501 | 2.5202 | -2.492 | 1.6706 | -0.69882 | 0.16461 | -0.016683 |
| 13 | -3.9887 | -0.017793 | -0.26327 | 0.49632 | -0.45368 | 0.23359 | -0.06923 | 0.011112 | -0.00075316 |  |
| 14 | 8.9848 | 0.083557 | -0.093153 | -0.1226 | 0.34532 | -0.33161 | 0.16816 | -0.047868 | 0.0072517 | -0.00045707 |
| 15 | 3.5335 | -0.085511 | -0.069037 | 0.13623 | -0.12787 | 0.075011 | -0.028039 | 0.0063441 | -0.00077693 | 3.8974e-05 |
| 16 | 3.0298 | 0.10102 | -0.16173 | 0.13251 | -0.065923 | 0.01895 | -0.0029235 | 0.00016018 | 1.2093e-05 | -1.4218e-06 |
| 17 | -0.70448 | 0.35208 | -0.32142 | 0.26081 | -0.13875 | 0.046075 | -0.0095561 | 0.0012087 | -8.5627e-05 | 2.6157e-06 |
| 18 | -1.2521 | -0.12815 | 0.012134 | 0.02484 | -0.016224 | 0.0049514 | -0.00086522 | 8.8417e-05 | -4.9327e-06 | 1.1647e-07 |
| 19 | -4.2139 | -0.043919 | 0.0078377 | 0.0014517 | -0.0011681 | 0.0002893 | -3.8207e-05 | 2.858e-06 | -1.1425e-07 | 1.9006e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.285 | mm | 0.0091 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 2.458 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
