# Miniature camera lens, 5 elements, 1.8942 mm

- lens: US11009681B2/table-1
- source: US11009681B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8942
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sintai Optical (Shenzhen) Co., Ltd. from the patent "Photographing lens".
It has 5 elements and 5 aspheric surfaces. The focal length is 1.8942 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.51 | 0.943 | 1.72 / 53 | element 1 |
| 2 | 2.733 | 1.635 | air |  |
| 3 | -273.841 | 3.289 | 1.66 / 20.4 | element 2, asphere |
| 4 | 62.909 | 2.156 | air | asphere |
| 5 | 4.973 | 3.277 | 1.61 / 63 | element 3 |
| 6 | -4.973 | 0.231 | air |  |
| 7 | infinity | -0.131 | air |  |
| 8 | 3.441 | 1.602 | 1.54 / 56 | element 4, asphere |
| 9 | -2.592 | 0.09 | air |  |
| 10 | -5.675 | 0.412 | 1.64 / 23 | element 5, asphere |
| 11 | 2.614 | 1.2 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 54.5 | filter or cover glass |
| 13 | infinity | 0.54 | air |  |
| 14 | infinity | 0.4 | 1.50 / 64.2 | filter or cover glass |
| 15 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.243E-03 | -5.12E-05 | -1.966E-05 | 1.343E-05 | -1.441E-06 |
| 4 | -164.364 | 2.514E-03 | -5.718E-04 | 4.702E-04 | -9.439E-05 | 8.644E-06 |
| 8 | -0.288 | -5.48E-04 | -3.8E-02 | 5.5E-02 | -4.4E-02 | 1.3E-02 |
| 10 | 4.605 | -4.5E-02 | 4.7E-02 | -1.3E-02 | -5.787E-04 | 8.94E-04 |
| 11 | -0.432 | -4.6E-02 | 6.1E-02 | -5.5E-02 | 4.3E-02 | -1.5E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8942 | mm | 0.0228 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.523 for 1.52 / 54.5, 1.544 for 1.54 / 56,
  1.661 for 1.66 / 20.4 the focal length is 1.896 mm and the rays meet; with the printed ones it is
  1.916 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
