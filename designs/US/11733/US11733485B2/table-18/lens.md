# Miniature camera lens, 5 elements, 1.46 mm, f/2.58

- lens: US11733485B2/table-18
- source: US11733485B2
- example: Table 18, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.46
- f_number: 2.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.46 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.5 from surface 1.
- Stop: surface 5.
- F-number 2.58 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8543 | 0.21 | 1.54 / 56.0 | element 1, asphere |
| 2 | 0.8247 | 0.025 | air | asphere |
| 3 | 0.5385 | 0.2614 | 1.54 / 56.0 | element 2, asphere |
| 4 | -1.2688 | 0.025 | air | asphere |
| 5 | infinity | 0.1829 | air | stop |
| 6 | -0.2545 | 0.2311 | 1.67 / 20.0 | element 3, asphere |
| 7 | -0.4506 | 0.025 | air | asphere |
| 8 | -4.7099 | 0.213 | 1.67 / 20.0 | element 4, asphere |
| 9 | -3.1092 | 0.0377 | air | asphere |
| 10 | -3.2573 | 0.21 | 1.63 / 23.0 | element 5, asphere |
| 11 | -5.8455 | 2.3087 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.1567 | -7.7668E-01 | 5.7246E+01 | -4.1932E+03 | 1.6596E+05 | -4.0954E+06 | 6.3243E+07 | -5.9535E+08 | 3.1246E+09 | -7.0115E+09 |
| 2 | 1.3279 | -1.6529E+01 | 2.6273E+02 | -7.5464E+03 | 1.8156E+05 | -2.4411E+06 | 6.736E+06 | 2.5823E+08 | -3.3043E+09 | 1.2559E+10 |
| 3 | -9.995 | -8.6968E+00 | 3.4982E+02 | -2.7456E+04 | 1.3652E+06 | -4.2772E+07 | 8.4819E+08 | -1.0335E+10 | 7.06E+10 | -2.0697E+11 |
| 4 | 19.7517 | -1.1485E+00 | -1.5851E+02 | 1.7598E+04 | -1.1725E+06 | 4.8234E+07 | -1.2277E+09 | 1.8891E+10 | -1.6101E+11 | 5.8424E+11 |
| 6 | -0.3154 | 5.2164E+00 | 6.844E+02 | -7.9602E+04 | 6.1854E+06 | -2.9679E+08 | 8.884E+09 | -1.6143E+11 | 1.6285E+12 | -6.9947E+12 |
| 7 | -18.1635 | -2.3209E+01 | 8.7965E+02 | -2.4379E+04 | 5.2002E+05 | -7.7124E+06 | 7.5568E+07 | -4.611E+08 | 1.57E+09 | -2.2526E+09 |
| 8 | 63.0999 | -4.443E+00 | 1.2781E+02 | -2.8595E+03 | 4.9226E+04 | -5.7959E+05 | 4.3274E+06 | -1.9258E+07 | 4.5877E+07 | -4.4077E+07 |
| 9 | -99 | 1.6893E+00 | -5.9991E+01 | 8.8856E+02 | -6.8097E+03 | 3.1093E+04 | -8.8649E+04 | 1.5285E+05 | -1.3706E+05 | 3.5574E+04 |
| 10 | -17.514 | 1.9527E+00 | -6.696E+01 | 8.6708E+02 | -6.4095E+03 | 3.1288E+04 | -1.0298E+05 | 2.1588E+05 | -2.5225E+05 | 1.1826E+05 |
| 11 | 85.832 | -1.0756E+00 | -4.4745E+00 | 7.1193E+01 | -5.6343E+02 | 3.0094E+03 | -1.1171E+04 | 2.754E+04 | -4.0092E+04 | 2.5934E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.46 | mm | 0.0162 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.449 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10.
- The patent prints two F-numbers: 6.5 at the image for this near object, and 2.58 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
