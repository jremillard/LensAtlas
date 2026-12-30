# Miniature camera lens, 7 elements, 4 mm, f/1.15

- lens: US11520141B2/table-5
- source: US11520141B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Dongguan Yutong Optical Technology Co., Ltd. from the patent "Optical
lens". It has 7 elements and 11 aspheric surfaces. The focal length is 4 mm at f/1.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number 1.15 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.60 | 0.97 | 1.59 / 68.6 | element 1 |
| 2 | 4.17 | 0.97 | air |  |
| 3 | 2.84 | 1.45 | 1.54 / 55.7 | element 2, asphere |
| 4 | 2.44 | 3.88 | air | asphere |
| 5 | -4.39 | 1.45 | 1.64 / 23.9 | element 3, asphere |
| 6 | -6.08 | 0.61 | air | asphere |
| 7 | 19.77 | 3.03 | 1.81 / 40.7 | element 4, asphere |
| 8 | -9.14 | 0.61 | air | asphere |
| 9 | 12.48 | 3.03 | 1.54 / 55.7 | element 5, asphere |
| 10 | -13.91 | 0.24 | air | asphere |
| 11 | -27.51 | 1.21 | 1.66 / 20.3 | element 6, asphere |
| 12 | 3.97 | 3.64 | 1.54 / 55.7 | element 7, asphere |
| 13 | -6.99 | 4.192486 | air | asphere |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.76 | -1.49E-03 | 4.78E-06 | -2.06E-05 | 1.56E-07 | 8.28E-08 | -3.32E-09 |
| 4 | -1.17 | 6.12E-04 | -3.65E-04 | -3.3E-05 | 5.84E-06 | -3.85E-07 | 9.35E-09 |
| 5 | -3.94 | -5.04E-03 | 1.54E-04 | 1.3E-05 | -3.4E-06 | 4.81E-07 | -3.99E-08 |
| 6 | -2.15 | 9.88E-04 | -6.88E-06 | 3.25E-06 | 1.03E-06 | -1.77E-07 | 5.05E-09 |
| 7 | 16.76 | 1.09E-03 | -1.86E-05 | 3.84E-06 | -1.14E-07 | -5.82E-09 | 1.96E-10 |
| 8 | -5.87 | 5.86E-04 | -6.39E-06 | 3.95E-06 | 6.2E-08 | 3.24E-09 | -2.8E-10 |
| 9 | 4.17 | 1.72E-03 | -7.37E-05 | 9.1E-07 | 2.08E-07 | -1.28E-08 | 3.2E-10 |
| 10 | -13.82 | -6.61E-04 | -2.63E-05 | 3.77E-07 | -1.84E-07 | -5.43E-09 | 1.12E-09 |
| 11 | -5 | -1.96E-03 | 4.91E-05 | 2.18E-06 | -4.44E-07 | -2.2E-08 | 2.21E-09 |
| 12 | -4.32 | 1.7E-03 | -1.52E-04 | 2.37E-05 | -1.57E-07 | -9.25E-08 | 2.91E-09 |
| 13 | -11.97 | -2.83E-03 | 2.45E-04 | -2.75E-06 | -6.61E-07 | 4.09E-08 | -5.23E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 4.27 for the last distance. There the rays do not meet: they come together 4.1925
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7 the focal length is
  3.981 mm and the rays meet; with the printed ones it is 3.934 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  8, 9, 10, 11, 12, 13, 14.
