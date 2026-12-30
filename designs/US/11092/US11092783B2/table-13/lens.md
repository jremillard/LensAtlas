# Miniature camera lens, 7 elements, 1.53 mm, f/2.29

- lens: US11092783B2/table-13
- source: US11092783B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.53
- f_number: 2.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.53 mm at f/2.29.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.29 (focal length divided by entrance pupil diameter).
- Field: image heights up to 1.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3285 | 0.2 | 1.55 / 56.1 | element 1, asphere |
| 2 | 0.5712 | 0.7598 | air | asphere |
| 3 | -4.1658 | 0.3235 | 1.67 / 20.3 | element 2, asphere |
| 4 | 19.4962 | 0.03 | air | asphere |
| 5 | 1.2688 | 0.2231 | 1.67 / 20.3 | element 3, asphere |
| 6 | 2.6564 | 0.1098 | air | asphere |
| 7 | 1.7848 | 0.4569 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.1355 | -0.1234 | air | asphere |
| 9 | infinity | 0.2226 | air | stop |
| 10 | -20.2320 | 0.2155 | 1.67 / 20.3 | element 5, asphere |
| 11 | 1.5291 | 0.1608 | air | asphere |
| 12 | 472.6924 | 0.3942 | 1.55 / 56.1 | element 6, asphere |
| 13 | -1.1135 | 0.8071 | air | asphere |
| 14 | -1.7418 | 0.2 | 1.55 / 56.1 | element 7, asphere |
| 15 | -15.5032 | 0.3175 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 17 | infinity | 0.2725 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.8047 | -1.0549E-01 | 1.9999E-02 | 0 | 0 | 0 |
| 2 | -0.6403 | -2.9924E-02 | 5.5539E-02 | 0 | 0 | 0 |
| 3 | -10 | 1.5504E-01 | -4.6335E-01 | 3.2921E-01 | -1.79E-01 | 0 |
| 4 | -10 | -5.5093E-01 | 4.7787E-01 | -2.7791E-01 | 7.0353E-02 | 0 |
| 5 | -9.9956 | -1.2236E-01 | -1.4212E+00 | 2.8452E+00 | -2.0855E+00 | 0 |
| 6 | -6.6535 | 2.188E-01 | -1.2917E+00 | 2.6563E+00 | -2.1628E+00 | 0 |
| 7 | -0.2244 | 1.6318E-01 | 2.2619E-01 | -2.1248E-01 | 0 | 0 |
| 8 | -4.4423 | -6.7354E-02 | -5.6628E-02 | 1.7576E-01 | 0 | 0 |
| 10 | 0 | -2.7354E-01 | 9.8077E-01 | -3.3141E+00 | 2.9002E+00 | 0 |
| 11 | -8.9574 | -2.6411E-01 | 1.6531E+00 | -3.7171E+00 | 3.5954E+00 | 0 |
| 12 | -10 | -2.0075E-01 | 3.26E-01 | 1.3545E+00 | -3.3904E+00 | 2.6298E+00 |
| 13 | -1.32 | -6.3692E-04 | -1.1724E-01 | 7.4522E-01 | -3.6156E-01 | 0 |
| 14 | -6.388 | -1.8158E-01 | 2.2969E-01 | -1.3521E-01 | 3.0687E-02 | 0 |
| 15 | 0 | -1.013E-01 | 7.9502E-02 | -4.2843E-02 | 6.7268E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.53 | mm | 0.0291 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.3 the focal length is 1.531 mm and the rays meet; with the printed ones it is
  1.507 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, none, 9, 10, 11, 12, 13, 14, 15, 16.
