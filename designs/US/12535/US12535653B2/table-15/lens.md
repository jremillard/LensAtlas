# Camera lens, 6 elements, 6.541 mm

- lens: US12535653B2/table-15
- source: US12535653B2
- example: Table 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.541
- f_number: not given
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ningbo Sunny Automotive Optech Co., Ltd. from the patent "Optical lens assembly and
electronic device". It has 6 elements and 6 aspheric surfaces. The focal length is 6.541 mm, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0106 | 1.2 | 1.52 / 64.21 | element 1 |
| 2 | 4.6823 | 4.164 | air |  |
| 3 | -6.212 | 5.2857 | 1.88 / 39.23 | element 2, asphere |
| 4 | -7.3464 | 1.0524 | air | asphere |
| 5 | infinity | -0.8 | air | stop in the patent, stop |
| 6 | 8.0464 | 3.5659 | 1.62 / 63.44 | element 3, asphere |
| 7 | -33.7204 | 0.6226 | air | asphere |
| 8 | 17.4473 | 2.5 | 1.85 / 23.79 | element 4 |
| 9 | 4.1592 | 4.5244 | 1.5 / 81.59 | element 5 |
| 10 | -75 | 1.1151 | air |  |
| 11 | 98 | 1.9857 | 1.68 / 31.09 | element 6, asphere |
| 12 | -86 | 0.4 | air | asphere |
| 13 | infinity | 0.55 | 1.52 / 64.21 |  |
| 14 | infinity | 1.7086 | air |  |
| 15 | infinity | 0.5 | 1.52 / 64.21 |  |
| 16 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.7485 | 3.0707E-04 | 1.9789E-05 | 3.6955E-07 | 7.2954E-08 | 1.7549E-09 | -2.3718E-10 | 1.0165E-11 |
| 4 | -0.3659 | 8.4171E-05 | 2.1687E-05 | -2.007E-06 | 1.3099E-07 | -4.7212E-09 | 9.4125E-11 | -8.1406E-13 |
| 6 | -0.3621 | -2.7111E-04 | 4.9174E-05 | -7.676E-06 | 8.1391E-07 | -5.2065E-08 | 1.8475E-09 | -2.7109E-11 |
| 7 | 13.1555 | -7.7E-04 | 3.5107E-05 | -1.6375E-06 | 1.7813E-07 | -1.3856E-08 | 6.3232E-10 | -1.1174E-11 |
| 11 | 52.2501 | -3.1051E-03 | -4.1085E-05 | -1.465E-06 | -4.5232E-07 | 7.6E-08 | -4.8543E-09 | 9.7846E-11 |
| 12 | 14.238 | -2.1774E-03 | -2.3236E-04 | 4.4864E-05 | -5.0794E-06 | 3.2486E-07 | -1.0883E-08 | 1.4665E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.5414 | mm | 0.0262 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 3.2836 | mm | 0.0131 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 4.633 | mm | 0.0927 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf` (calculated 3.26608): BFL 3.2836 is the sum of the spacings from S12 to
  the image plane (0.4+0.55+1.7086+0.5+0.125); the paraxial focus is 0.018 mm short of it.
