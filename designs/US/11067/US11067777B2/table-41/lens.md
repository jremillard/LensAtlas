# Miniature camera lens, 7 elements, 1.3 mm, f/1.55

- lens: US11067777B2/table-41
- source: US11067777B2
- example: Table 41, TABLE-US-00041 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
- f_number: 1.55
- half_field_deg: 86.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.3 mm at f/1.55, with a half field
of 86.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.55 (focal length divided by entrance pupil diameter).
- Half field: 86.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.4850 | 0.23 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.1911 | 2.8528 | air | asphere |
| 3 | 3.8454 | 0.4484 | 1.55 / 64.1 | element 2, asphere |
| 4 | -12.8060 | 0.0914 | air | asphere |
| 5 | -9.2138 | 0.23 | 1.67 / 20.4 | element 3, asphere |
| 6 | -26.1110 | 0.03 | air | asphere |
| 7 | infinity | 0.03 | air | stop |
| 8 | 1.8814 | 0.7518 | 1.55 / 64.1 | element 4, asphere |
| 9 | -3.4353 | 0.4928 | air | asphere |
| 10 | -3.5099 | 0.23 | 1.67 / 20.4 | element 5, asphere |
| 11 | 16.2540 | 0.03 | air | asphere |
| 12 | 2.4791 | 0.8314 | 1.54 / 55.7 | element 6, asphere |
| 13 | -2.4871 | 0.4065 | air | asphere |
| 14 | -1.4819 | 0.23 | 1.67 / 20.4 | element 7, asphere |
| 15 | -15.1467 | 0.315 | air | asphere |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 8.3872 | -7.4484E-03 | 1.8146E-04 | 2.1218E-05 | -1.6507E-06 | -3.565E-08 |
| 2 | -0.5053 | 1.5942E-02 | -2.0335E-03 | 4.8605E-03 | -1.8923E-03 | 2.1724E-05 |
| 3 | -1.4486 | -8.4429E-03 | -1.4517E-02 | 1.8873E-03 | -6.4166E-03 | 2.296E-28 |
| 4 | 85.6668 | -2.4558E-02 | -3.315E-02 | -1.4564E-02 | 2.1676E-05 | 0 |
| 5 | 74.6697 | -1.3827E-02 | -4.7338E-02 | -3.4528E-02 | 2.8322E-04 | 0 |
| 6 | 99 | 1.1061E-02 | -2.232E-02 | -2.8305E-02 | -8.6762E-04 | 0 |
| 8 | -0.1739 | -6.1893E-03 | 4.4227E-03 | -2.9603E-03 | 2.7664E-03 | 0 |
| 9 | 3.6202 | -5.9389E-02 | 3.5069E-02 | 2.2365E-02 | -7.6794E-03 | 0 |
| 10 | 6.1375 | -5.0357E-02 | 2.3768E-02 | 3.0652E-02 | -1.3995E-02 | 0 |
| 11 | 88.7482 | 5.1637E-02 | 2.0798E-02 | 1.1826E-02 | -3.1278E-03 | 0 |
| 12 | 2.3462 | -5.2543E-02 | -9.6078E-03 | 2.0843E-03 | -5.4075E-03 | 0 |
| 13 | 2.6429 | -4.219E-02 | 6.1484E-03 | 3.1427E-03 | -1.8954E-03 | 0 |
| 14 | 0.2911 | -2.0163E-02 | -2.1441E-03 | 3.368E-03 | 8.8409E-03 | 0 |
| 15 | 99 | -9.1787E-03 | 1.4391E-03 | 2.5869E-03 | -1.7348E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.0264 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 1.84 mm as image height at the edge of the field.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7, 1.546 for 1.55 / 64.1,
  1.666 for 1.67 / 20.4 the focal length is 1.302 mm and the rays meet; with the printed ones it is
  1.277 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
