# Miniature camera lens, 5 elements, 3.6 mm, f/2.68

- lens: US9304288B2/table-3
- source: US9304288B2
- example: TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.68
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
photographing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.6 mm at
f/2.68, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.68 (focal length divided by entrance pupil diameter).
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -137.814 | 0.699 | 1.531 / 56.51 | element 1, asphere |
| 3 | -2.158 | 0.227 | air | asphere |
| 4 | 5.129 | 0.4 | 1.632 / 23.3 | element 2, asphere |
| 5 | 1.711 | 0.111 | air | asphere |
| 6 | 2.786 | 0.756 | 1.531 / 56.51 | element 3, asphere |
| 7 | 14.853 | 0.479 | air | asphere |
| 8 | -4.706 | 0.781 | 1.531 / 56.51 | element 4, asphere |
| 9 | -0.758 | 0.04 | air | asphere |
| 10 | 40.997 | 0.546 | 1.531 / 56.51 | element 5, asphere |
| 11 | 0.810 | 0.411 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.5933E-02 | -2.3605E-02 | 3.4705E-03 | -1.8004E-02 | 0 | 0 |
| 3 | 0 | -1.741E-02 | -1.2926E-02 | -4.0911E-02 | 3.5769E-02 | 0 | 0 |
| 4 | 0 | -9.5488E-02 | 3.8869E-02 | -5.0329E-02 | -1.351E-02 | 0 | 0 |
| 5 | 0 | -2.128E-01 | 1.4835E-01 | -9.5895E-02 | -3.2732E-02 | 0 | 0 |
| 6 | 0 | -9.864E-02 | 5.5897E-02 | 5.6651E-02 | -8.6393E-02 | 0 | 0 |
| 7 | 0 | -5.5907E-02 | -2.0992E-02 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.0341E-01 | 1.1409E-01 | -7.7735E-02 | 4.5531E-03 | 0 | 0 |
| 9 | -3.412 | -1.2268E-01 | 1.1008E-01 | -3.9229E-02 | 9.1334E-03 | -1.0241E-03 | 0 |
| 10 | 0 | -2.4247E-02 | -2.9637E-03 | 3.8644E-03 | -3.9685E-04 | -6.1814E-05 | 0 |
| 11 | -4.9874 | -7.5804E-02 | 3.4728E-02 | -1.1776E-02 | 2.3755E-03 | -2.4491E-04 | 9.3841E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
