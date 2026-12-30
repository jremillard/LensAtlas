# Miniature camera lens, 6 elements, 5.39 mm, f/1.84

- lens: US11668908B2/table-7
- source: US11668908B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 1.84
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.39 mm at f/1.84, with a half field
of 39.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6117 behind surface 1, as printed in the patent.
- F-number 1.84 (focal length divided by entrance pupil diameter).
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0488 | 0.9026 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.0822 | 0.04 | air | asphere |
| 3 | 8.8450 | 0.4334 | 1.68 / 19.2 | element 2, asphere |
| 4 | 4.1385 | 0.4788 | air | asphere |
| 5 | -18.7761 | 0.3931 | 1.55 / 56.1 | element 3, asphere |
| 6 | -23.8521 | 0.1518 | air | asphere |
| 7 | 2663.5280 | 0.35 | 1.67 / 20.4 | element 4, asphere |
| 8 | 72.2376 | 0.5502 | air | asphere |
| 9 | 15.5731 | 0.692 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.8828 | 0.96 | air | asphere |
| 11 | -4.7813 | 0.4879 | 1.54 / 55.9 | element 6, asphere |
| 12 | 3.1843 | 0.4663 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4675 | 3.6597E-02 | 1.372E-03 | -6.25E-03 | 1.1799E-02 | -1.232E-02 | 8.171E-03 | -3.4E-03 | 8.09E-04 | -8.7E-05 |
| 2 | -5.8425 | -4.502E-02 | 6.0343E-02 | -5.622E-02 | 4.3536E-02 | -2.835E-02 | 1.4877E-02 | -5.9E-03 | 1.543E-03 | -1.9E-04 |
| 3 | -18.8001 | -4.309E-02 | 6.009E-02 | -5.12E-02 | 3.969E-02 | -2.63E-02 | 1.4787E-02 | -6.27E-03 | 1.749E-03 | -2.3E-04 |
| 4 | -6.1956 | 5.499E-03 | 1.6481E-02 | 1.52E-05 | -4.272E-02 | 1.2868E-01 | -1.9141E-01 | 1.6152E-01 | -7.295E-02 | 1.3903E-02 |
| 5 | -89.8558 | -4.294E-02 | -3.926E-02 | 1.5235E-01 | -4.5562E-01 | 8.1735E-01 | -9.1536E-01 | 6.2281E-01 | -2.3566E-01 | 3.8254E-02 |
| 6 | -27.6991 | -9.018E-02 | 4.0131E-02 | -3.417E-02 | 1.6911E-02 | -3.24E-03 | -1.36E-02 | 1.651E-02 | -7.27E-03 | 1.179E-03 |
| 7 | -99 | -1.3196E-01 | 7.0207E-02 | -4.015E-02 | 3.9166E-02 | -4.375E-02 | 2.4079E-02 | -5.77E-03 | 5.55E-04 | -3.8E-05 |
| 8 | -76.6922 | -1.0026E-01 | 4.0889E-02 | -1.401E-02 | 1.251E-02 | -1.461E-02 | 8.833E-03 | -2.87E-03 | 5.23E-04 | -4.3E-05 |
| 9 | -88.4504 | -2.521E-02 | -1.954E-02 | 1.742E-02 | -1.312E-02 | 7.871E-03 | -3.18E-03 | 7.6E-04 | -9.5E-05 | 4.79E-06 |
| 10 | -4.2639 | -1.5E-03 | -1.631E-02 | 7.288E-03 | -2.19E-03 | 7.33E-04 | -1.8E-04 | 2.51E-05 | -1.7E-06 | 4.54E-08 |
| 11 | 0.0727 | -8.232E-02 | 2.6057E-02 | -2.92E-03 | 6.96E-05 | 1.26E-05 | -8E-07 | -3E-08 | 4.02E-09 | -1E-10 |
| 12 | -15.8915 | -4.346E-02 | 1.2281E-02 | -2.5E-03 | 4.05E-04 | -5.3E-05 | 5.02E-06 | -3.1E-07 | 1.08E-08 | -1.6E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.087 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 5.388 mm
  and the rays meet; with the printed ones it is 5.312 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent does not print the F-number and the field directly. They follow from two conditions of
  its Table 19: TTL f / (ImgH EPD) = 2.51 and f tan(half field) = 4.47 mm. The image height is 4.58
  mm.
