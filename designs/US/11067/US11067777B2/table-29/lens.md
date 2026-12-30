# Miniature camera lens, 7 elements, 0.97 mm, f/1.85

- lens: US11067777B2/table-29
- source: US11067777B2
- example: Table 29, TABLE-US-00029 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.97
- f_number: 1.85
- half_field_deg: 87.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 0.97 mm at f/1.85, with a half field
of 87.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 87.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5918 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 0.9444 | 0.7437 | air | asphere |
| 3 | 1.8772 | 0.3026 | 1.55 / 64.1 | element 2, asphere |
| 4 | 2.3699 | 0.6262 | air | asphere |
| 5 | -5.9421 | 1.535 | 1.67 / 20.4 | element 3, asphere |
| 6 | -6.5596 | 0.7481 | air | asphere |
| 7 | infinity | -0.1185 | air | stop |
| 8 | 1.6170 | 0.4352 | 1.55 / 64.1 | element 4, asphere |
| 9 | -4.6912 | 0.2695 | air | asphere |
| 10 | 3.0982 | 0.26 | 1.67 / 20.4 | element 5, asphere |
| 11 | 1.1592 | 0.044 | air | asphere |
| 12 | 1.4184 | 0.9888 | 1.54 / 55.7 | element 6, asphere |
| 13 | -1.3123 | 0.3507 | air | asphere |
| 14 | -1.8297 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 15 | 24.6668 | 0.8147 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.8741 | 1.2826E-03 | 7.3034E-07 | -8.1294E-07 | 8.113E-07 | -3.1954E-08 |
| 2 | -0.7679 | -2.3134E-02 | 1.5975E-02 | -9.3149E-03 | 3.7093E-03 | 1.9472E-05 |
| 3 | 0.5053 | -1.6514E-02 | 5.1182E-03 | -5.0195E-03 | -3.4533E-03 | 0 |
| 4 | 2.2997 | 3.0588E-02 | -1.6418E-03 | 5.8917E-03 | -1.2445E-02 | 0 |
| 5 | 18.4808 | -1.8137E-02 | -6.9177E-04 | -6.602E-03 | 6.1738E-03 | 0 |
| 6 | 28.9475 | 7.9615E-03 | 1.1855E-02 | 1.0128E-02 | 9.5601E-03 | 0 |
| 8 | 0.4975 | -1.6064E-02 | -1.4605E-02 | 0 | 0 | 0 |
| 9 | 7.4179 | -5.074E-02 | 1.6488E-02 | -1.0927E-02 | 2.2712E-02 | 0 |
| 10 | -46.4407 | -1.6294E-01 | -2.2531E-02 | -6.6031E-02 | 7.7772E-02 | 0 |
| 11 | -8.5503 | -1.7955E-02 | 7.3796E-02 | -4.7271E-03 | -1.8364E-02 | 0 |
| 12 | -12.2639 | 1.678E-02 | 3.0114E-02 | -1.0226E-02 | -3.6412E-02 | 0 |
| 13 | -2.1012 | -5.4394E-02 | -4.8087E-02 | 1.1225E-02 | -4.9931E-03 | 0 |
| 14 | 0.1919 | -1.287E-01 | -2.5242E-02 | 1.5765E-02 | 3.5424E-02 | 0 |
| 15 | 0 | -1.4385E-01 | 2.8408E-03 | 1.1402E-02 | -6.0616E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.97 | mm | 0.0157 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 1.43 mm as image height at the edge of the field.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7, 1.667 for 1.67 / 20.4
  the focal length is 0.9724 mm and the rays meet; with the printed ones it is 0.9598 mm. These
  finer indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
