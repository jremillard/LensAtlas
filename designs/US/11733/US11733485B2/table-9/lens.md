# Miniature camera lens, 4 elements, 1.74 mm, f/1.82

- lens: US11733485B2/table-9
- source: US11733485B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.74
- f_number: 1.82
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.74 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.0344 from surface 1.
- Stop: surface 5.
- F-number 1.82 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7747 | 0.6148 | 1.54 / 56.1 | element 1, asphere |
| 2 | -0.9387 | 0.03 | air | asphere |
| 3 | 3.8326 | 0.3029 | 1.66 / 20.4 | element 2, asphere |
| 4 | 1.3702 | 0.0839 | air | asphere |
| 5 | infinity | 0.1578 | air | stop |
| 6 | -0.4651 | 0.3 | 1.66 / 20.4 | element 3, asphere |
| 7 | -0.9232 | 0.03 | air | asphere |
| 8 | 0.6603 | 0.4885 | 1.54 / 56.1 | element 4, asphere |
| 9 | 2.0478 | 0.8468 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 2.8652 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -9.2194 | 5.9267E-03 | 1.203E-01 | -9.6993E-02 | 7.2197E-01 |
| 2 | -7.9314 | -2.2017E-01 | 1.5093E+00 | -4.1724E+00 | 7.1253E+00 |
| 3 | -99 | -1.3687E-01 | -3.3845E-01 | 0 | 0 |
| 4 | -17.4651 | -6.4708E-01 | -3.0846E-02 | 1.979E+00 | -6.714E+00 |
| 6 | -4.304 | 9.3049E-02 | 5.8262E-01 | 9.7251E-01 | -1.7735E+00 |
| 7 | -6.4178 | -2.1329E-01 | 8.4329E-01 | 0 | 0 |
| 8 | -4.4469 | -7.2495E-02 | 3.4935E-01 | -1.591E+00 | 1.3958E+00 |
| 9 | -2.3809 | -1.5055E-01 | 3.6264E-01 | -1.1311E+00 | 8.8684E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.0317 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.661 for 1.66 / 20.4 the focal length is 1.744 mm and the rays meet; with the printed ones it is
  1.765 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10.
- The patent prints two F-numbers: 5.5 at the image for this near object, and 1.82 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
