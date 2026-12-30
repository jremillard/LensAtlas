# Camera lens, 7 elements, 8.758 mm, f/1.43

- lens: US12449640B2/table-4
- source: US12449640B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.758
- f_number: 1.43
- half_field_deg: 30.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 4 aspheric surfaces. The focal length is 8.758 mm at f/1.43, with a half field of 30.55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.43 (focal length divided by entrance pupil diameter).
- Half field: 30.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.46520 | 0.998 | 1.5481 / 45.78 | element 1 |
| 2 | 8.59874 | 2.964 | air |  |
| 3 | 42.98107 | 3.5 | 1.8062 / 40.91 | element 2, asphere |
| 4 | -15.60883 | 3.407 | air | asphere |
| 5 | infinity | 2.771 | air | stop |
| 6 | 9.89450 | 3.654 | 1.4970 / 81.55 | element 3 |
| 7 | -11.12066 | 0.5 | 1.7888 / 28.43 | element 4 |
| 8 | -22.21528 | 0.1 | air |  |
| 9 | 25.80698 | 0.5 | 1.7888 / 28.43 | element 5 |
| 10 | 6.98348 | 3.753 | 1.8160 / 46.62 | element 6 |
| 11 | -20.69446 | 0.1 | air |  |
| 12 | 9.24551 | 1.292 | 1.6930 / 52.93 | element 7, asphere |
| 13 | 4.29146 | 2.194 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.20 | filter or cover glass |
| 15 | infinity | 2.96 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.20 | filter or cover glass |
| 17 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.1819422E-04 | -7.5283287E-06 | -9.1982304E-09 | -1.9021301E-08 | 8.2965064E-10 | -2.3464025E-11 | 0 |
| 4 | 0 | -3.2861488E-04 | -5.2631022E-06 | -3.9046962E-08 | -7.7596891E-10 | -5.4353054E-11 | -1.0459621E-13 | 0 |
| 12 | 0 | -3.3564302E-03 | -1.9532312E-05 | 5.6389325E-06 | -1.8127486E-07 | -1.1239438E-08 | 1.0814989E-09 | -2.4777305E-11 |
| 13 | 0 | -4.7077616E-03 | -2.8475151E-05 | -1.1213061E-06 | 1.4458535E-06 | -2.4194129E-07 | 1.5389787E-08 | -3.8569471E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.758 | mm | 0.035 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.55 deg | 4.626 | mm | 0.0925 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
