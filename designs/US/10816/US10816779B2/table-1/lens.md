# Wide-angle lens, 4 elements, 0.67 mm

- lens: US10816779B2/table-1
- source: US10816779B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.67
- f_number: not given
- half_field_deg: 61.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Wide-angle lens assembly and
imaging device". It has 4 elements and 7 aspheric surfaces. The focal length is 0.67 mm, with a half
field of 61.1 degrees.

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
- Half field: 61.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.8067 | 0.2 | 1.62 / 60.5 | element 1, asphere |
| 2 | 0.4714 | 0.5004 | air | asphere |
| 3 | 0.6957 | 0.5878 | 1.73 / 29 | element 2, asphere |
| 4 | 5.7042 | 0.33 | air | asphere |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | infinity | 0.2354 | 1.73 / 29 | 5 in the patent, element 3 |
| 7 | -8.1984 | 0.057 | air | 6 in the patent, asphere |
| 8 | 9.1994 | 0.5719 | 1.62 / 60.5 | 7 in the patent, element 4, asphere |
| 9 | -0.7455 | 0.2467 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.2312 | 4.6844E-02 | -9.6299E-03 | 1.2872E-03 | -5.7E-05 |
| 2 | -0.8618 | -9.2236E-01 | 6.709E-01 | -4.229E-01 | 5.6774E-02 |
| 3 | -0.8704 | -2.8428E-01 | -4.0157E-01 | 3.9469E-01 | -1.1175E-01 |
| 4 | -0.5186 | -1.742E-01 | 1.9699E-01 | -1.3978E-01 | 3.1178E-02 |
| 7 | -10.4834 | -7.5655E-01 | 1.2502E+01 | -4.6861E+01 | 4.0085E+01 |
| 8 | 0 | -1.3701E+00 | 7.0425E+00 | -9.2735E+00 | -9.6285E+00 |
| 9 | 0.1132 | 3.0943E-01 | 2.6121E-01 | -2.7029E+00 | 7.0344E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.67 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.73 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.03 | mm | 0.00824 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.22 | mm | 0.0898 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
