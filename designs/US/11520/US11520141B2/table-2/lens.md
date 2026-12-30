# Miniature camera lens, 7 elements, 3.3 mm, f/1

- lens: US11520141B2/table-2
- source: US11520141B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Dongguan Yutong Optical Technology Co., Ltd. from the patent "Optical
lens". It has 7 elements and 11 aspheric surfaces. The focal length is 3.3 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number 1 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.99 | 0.8 | 1.59 / 68.9 | element 1 |
| 2 | 4.28 | 0.8 | air |  |
| 3 | 2.57 | 1.2 | 1.54 / 55.7 | element 2, asphere |
| 4 | 1.99 | 3.2 | air | asphere |
| 5 | -3.20 | 1.2 | 1.64 / 23.9 | element 3, asphere |
| 6 | -5.11 | 0.5 | air | asphere |
| 7 | 19.02 | 2.5 | 1.81 / 40.7 | element 4, asphere |
| 8 | -7.07 | 0.5 | air | asphere |
| 9 | 9.63 | 2.5 | 1.54 / 55.7 | element 5, asphere |
| 10 | -10.61 | 0.2 | air | asphere |
| 11 | -46.28 | 1 | 1.66 / 20.3 | element 6, asphere |
| 12 | 3.50 | 3 | 1.54 / 55.7 | element 7, asphere |
| 13 | -6.43 | 3.28485 | air | asphere |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.76 | -2.04E-03 | -4.11E-04 | -2.76E-05 | 8.99E-07 | 2.82E-07 | -1.41E-08 |
| 4 | -1.35 | 2.56E-03 | -4.57E-04 | -2.04E-04 | 3.2E-05 | -1.47E-06 | -8.76E-09 |
| 5 | -3.71 | -1.02E-02 | -2.89E-05 | 4.9E-05 | -1.14E-05 | 3.28E-06 | -3.75E-07 |
| 6 | -1.14 | 9.71E-04 | -2.03E-04 | -1.11E-05 | 6.9E-06 | -6.26E-07 | 9.23E-09 |
| 7 | 5.56 | 1.22E-03 | -8.5E-05 | 1.12E-05 | -6.22E-07 | -5.9E-09 | 4.7E-10 |
| 8 | -7.04 | 1.05E-03 | -6.23E-05 | 7.71E-06 | -2.22E-07 | -1.57E-08 | 4.81E-10 |
| 9 | 4.2 | 3.37E-03 | -2.15E-04 | 1.27E-06 | 1.09E-06 | -9.47E-08 | 2.99E-09 |
| 10 | -5.95 | -8.39E-04 | 1.23E-04 | 1.28E-05 | -9.06E-07 | -9.55E-08 | 6.61E-09 |
| 11 | -5 | -2.23E-03 | 1.24E-04 | 1.84E-05 | -1.19E-06 | -1.29E-07 | 6.58E-09 |
| 12 | -2.28 | 2.32E-03 | -6.3E-04 | 1.01E-04 | 3.18E-06 | -5.02E-07 | -1.86E-08 |
| 13 | -39.79 | -6.95E-03 | 8E-04 | 5.9E-06 | -5.19E-06 | 3.33E-08 | 1.9E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.105 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 3.32 for the last distance. There the rays do not meet: they come together 3.2849
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7 the focal length is
  3.287 mm and the rays meet; with the printed ones it is 3.248 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  8, 9, 10, 11, 12, 13, 14.
