# Miniature camera lens, 6 elements, 1.5 mm, f/1.58

- lens: US11733485B2/table-22
- source: US11733485B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.5
- f_number: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 1.5 mm at f/12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.9 from surface 1.
- Stop: surface 7.
- F-number 1.58 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9195 | 0.2 | 1.58 / 30.5 | element 1, asphere |
| 2 | 0.8788 | 0.025 | air | asphere |
| 3 | 0.6954 | 0.15 | 1.63 / 24.1 | element 2, asphere |
| 4 | 0.4427 | 0.025 | air | asphere |
| 5 | 0.4275 | 0.2865 | 1.54 / 56.0 | element 3, asphere |
| 6 | -1.4413 | 0.025 | air | asphere |
| 7 | infinity | 0.3476 | air | stop |
| 8 | -0.3210 | 0.2 | 1.65 / 21.5 | element 4, asphere |
| 9 | -0.7549 | 0.025 | air | asphere |
| 10 | 1.0717 | 0.2 | 1.54 / 56.0 | element 5, asphere |
| 11 | 0.7414 | 0.041 | air | asphere |
| 12 | 1.0048 | 0.2206 | 1.67 / 20.0 | element 6, asphere |
| 13 | 3.5183 | 2.071 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.3544 | -3.0616E-01 | -7.1679E-01 | -4.7569E+01 | 7.7393E+02 | -1.005E+04 | 7.9058E+04 | -3.6031E+05 | 8.5944E+05 | -8.0036E+05 |
| 2 | 1.927 | -8.7266E+00 | 9.7672E+00 | 2.9645E+02 | 1.8172E+02 | -5.4595E+04 | 6.1977E+05 | -3.3367E+06 | 9.2089E+06 | -1.0509E+07 |
| 3 | -10.8922 | -3.8149E+00 | -3.1509E+01 | 4.3522E+02 | 7.6989E+03 | -2.0749E+05 | 2.0625E+06 | -1.0956E+07 | 3.0962E+07 | -3.6736E+07 |
| 4 | -2.3666 | -1.7264E+00 | 2.4595E+01 | -8.6033E+02 | 3.1045E+04 | -5.7825E+05 | 6.0293E+06 | -3.628E+07 | 1.1819E+08 | -1.6186E+08 |
| 5 | -1.2323 | -2.6235E+00 | 4.7573E+01 | -1.3334E+03 | 3.5374E+04 | -5.8741E+05 | 5.9154E+06 | -3.5604E+07 | 1.1856E+08 | -1.6925E+08 |
| 6 | 9.5834 | -1.0282E-01 | -4.0256E+00 | 2.2353E+02 | -5.5293E+03 | 9.2194E+04 | -9.5308E+05 | 5.9265E+06 | -2.0069E+07 | 2.7669E+07 |
| 8 | -0.1793 | 5.9983E+00 | 8.4255E+01 | -6.3395E+03 | 2.9941E+05 | -8.5353E+06 | 1.5293E+08 | -1.6781E+09 | 1.0315E+10 | -2.7179E+10 |
| 9 | -23.6413 | -1.6681E+01 | 4.155E+02 | -9.4179E+03 | 1.7498E+05 | -2.3429E+06 | 2.1126E+07 | -1.205E+08 | 3.9135E+08 | -5.4986E+08 |
| 10 | -29.5381 | -1.3861E+01 | 2.4555E+02 | -5.915E+03 | 1.1149E+05 | -1.445E+06 | 1.204E+07 | -6.1143E+07 | 1.7104E+08 | -1.9917E+08 |
| 11 | -10.5193 | -4.237E-01 | -9.9529E+01 | 1.8116E+03 | -1.7264E+04 | 9.9567E+04 | -3.5983E+05 | 8.026E+05 | -1.0198E+06 | 5.7081E+05 |
| 12 | -43.6792 | 1.8655E+00 | -9.8874E+01 | 1.497E+03 | -1.2692E+04 | 6.6731E+04 | -2.2311E+05 | 4.6392E+05 | -5.4982E+05 | 2.8484E+05 |
| 13 | 23.0099 | -2.1731E+00 | 4.6685E+00 | 2.1227E+01 | -2.3851E+02 | 9.734E+02 | -2.2304E+03 | 2.9789E+03 | -2.1733E+03 | 6.4956E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.0212 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.538 for 1.54 / 56.0, 1.5846 for 1.58 / 30.5,
  1.6329 for 1.63 / 24.1, 1.6571 for 1.65 / 21.5, 1.6758 for 1.67 / 20.0 the focal length is 1.507
  mm and the rays meet; with the printed ones it is 1.485 mm. These finer indices are calculated
  from the printed focal lengths of the single lenses.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12.
- The patent prints two F-numbers: 4.88 at the image for this near object, and 1.58 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
