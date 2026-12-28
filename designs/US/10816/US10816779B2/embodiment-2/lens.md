# Wide-angle lens, 4 elements, 0.67 mm

- lens: US10816779B2/embodiment-2
- source: US10816779B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.67
- f_number: not given
- half_field_deg: 61.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Wide-angle lens assembly and
imaging device". It has 4 elements and 7 aspheric surfaces. The focal length is 0.67 mm, with a half
field of 61.9 degrees.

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
- Half field: 61.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 0.2 | 1.62 / 60.5 | element 1, asphere |
| 2 | 0.4559 | 0.5052 | air | asphere |
| 3 | 0.6893 | 0.5725 | 1.73 / 29 | element 2, asphere |
| 4 | 5.1063 | 0.3061 | air | asphere |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | infinity | 0.2364 | 1.73 / 29 | 5 in the patent, element 3 |
| 7 | -7.4217 | 0.058 | air | 6 in the patent, asphere |
| 8 | 9.1663 | 0.5788 | 1.62 / 60.5 | 7 in the patent, element 4, asphere |
| 9 | -0.7493 | 0.2366 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5 | 2.8743E-02 | -5.6735E-03 | 1.0365E-03 | -5.8854E-05 |
| 2 | -0.8666 | -7.6936E-01 | 3.4368E-01 | -2.5167E-01 | 3.1893E-02 |
| 3 | -0.8775 | -2.3508E-01 | -5.3032E-01 | 4.9436E-01 | -1.3742E-01 |
| 4 | -2.1101 | -2.0343E-01 | 3.4725E-01 | -4.0023E-01 | 1.6882E-01 |
| 7 | -0.000000000000009946 | -8.9376E-01 | 1.4936E+01 | -6.5435E+01 | 9.5592E+01 |
| 8 | 0.000000000000001299 | -1.5897E+00 | 8.4218E+00 | -1.385E+01 | -1.7874E+00 |
| 9 | 0.1081 | 2.3742E-01 | 5.5112E-01 | -3.8162E+00 | 8.191E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.67 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.74 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.03 | mm | 0.00824 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.16 | mm | 0.0813 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
