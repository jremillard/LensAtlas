# Miniature camera lens, 5 elements, 6.67 mm, f/2.48

- lens: US12253655B2/table-13
- source: US12253655B2
- example: Table 7a, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.67
- f_number: 2.48
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.67
mm at f/2.48, with a half field of 17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.541 behind surface 1, as printed in the patent.
- F-number 2.48 (focal length divided by entrance pupil diameter).
- Half field: 17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.844 | 1.1934 | 1.54 / 56.11 | element 1, asphere |
| 2 | -26.515 | 0.1088 | air | asphere |
| 3 | 14.382 | 0.2597 | 1.66 / 20.38 | element 2, asphere |
| 4 | 3.084 | 1.3197 | air | asphere |
| 5 | -3.126 | 0.26 | 1.54 / 56.11 | element 3, asphere |
| 6 | -6.312 | 0.7417 | air | asphere |
| 7 | -6.431 | 0.9799 | 1.66 / 20.38 | element 4, asphere |
| 8 | -2.700 | 0.3066 | air | asphere |
| 9 | -1.703 | 0.4381 | 1.54 / 56.11 | element 5, asphere |
| 10 | -3.600 | 0.3371 | air | asphere |
| 11 | infinity | 0.11 | air |  |
| 12 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.819 | 3.418E-02 | -2.44E-03 | 6.2E-03 | -6.72E-03 | 4.1E-03 | -9.2E-04 | -3.7E-04 | 2.6E-04 | -5E-05 |
| 2 | -99 | -8.565E-02 | 1.83E-01 | -1.79E-01 | 6.95E-02 | 4.174E-02 | -7.078E-02 | 3.959E-02 | -1.063E-02 | 1.16E-03 |
| 3 | -21.39 | -1.487E-01 | 3.027E-01 | -1.649E-01 | -3.144E-01 | 8.044E-01 | -8.574E-01 | 5.071E-01 | -1.619E-01 | 2.182E-02 |
| 4 | -3.599 | -5.408E-02 | 1.629E-01 | 4.51E-02 | -5.885E-01 | 1.117E+00 | -9.788E-01 | 3.236E-01 | 7.505E-02 | -5.805E-02 |
| 5 | -3.817 | -5.298E-02 | 1.4E-01 | -3.375E-01 | 8.252E-01 | -1.602E+00 | 1.983E+00 | -1.44E+00 | 5.59E-01 | -8.966E-02 |
| 6 | -56.83 | -2.245E-02 | 1.149E-01 | -1.256E-01 | 1.604E-01 | -3.163E-01 | 4.124E-01 | -2.827E-01 | 9.57E-02 | -1.273E-02 |
| 7 | 7.826 | -5.2E-03 | -3.994E-02 | 2.144E-01 | -5.216E-01 | 7.116E-01 | -5.981E-01 | 3.014E-01 | -8.205E-02 | 9.21E-03 |
| 8 | -2.37 | 3.207E-02 | -5.103E-02 | 1.535E-02 | 4.201E-02 | -6.592E-02 | 4.56E-02 | -1.782E-02 | 3.89E-03 | -3.7E-04 |
| 9 | -2.424 | 2.058E-01 | -2.445E-01 | 1.466E-02 | 2.313E-01 | -2.449E-01 | 1.241E-01 | -3.482E-02 | 5.21E-03 | -3.3E-04 |
| 10 | -2.433 | 1.869E-01 | -1.983E-01 | 4.555E-02 | 6.31E-02 | -6.113E-02 | 2.53E-02 | -5.73E-03 | 7E-04 | -4E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.67 | mm | 0.132 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.11 the focal length is
  6.682 mm and the rays meet; with the printed ones it is 6.791 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
