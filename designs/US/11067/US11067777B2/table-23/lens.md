# Miniature camera lens, 7 elements, 1.17 mm, f/1.35

- lens: US11067777B2/table-23
- source: US11067777B2
- example: Table 23, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.17
- f_number: 1.35
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.17 mm at f/1.35, with a half field
of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.35 (focal length divided by entrance pupil diameter).
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.0872 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 0.8846 | 2.1774 | air | asphere |
| 3 | 1.9307 | 0.3383 | 1.55 / 64.1 | element 2, asphere |
| 4 | 2.5470 | 0.4152 | air | asphere |
| 5 | -10.4310 | 0.239 | 1.67 / 20.4 | element 3, asphere |
| 6 | -12.2179 | 0.2969 | air | asphere |
| 7 | infinity | -0.2387 | air | stop |
| 8 | 2.2588 | 0.7502 | 1.55 / 64.1 | element 4, asphere |
| 9 | -2.7203 | 0.3944 | air | asphere |
| 10 | 3.1672 | 0.26 | 1.67 / 20.4 | element 5, asphere |
| 11 | 1.2493 | 0.0483 | air | asphere |
| 12 | 1.7227 | 1.1251 | 1.54 / 55.7 | element 6, asphere |
| 13 | -1.4035 | 0.3134 | air | asphere |
| 14 | -6.3431 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 15 | 3.3322 | 0.8804 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -25.8306 | -1.555E-03 | -4.7647E-07 | -1.6844E-06 | 1.0143E-06 | -3.565E-08 |
| 2 | -0.873 | 2.1369E-03 | 6.7554E-03 | 4.1736E-03 | -1.5156E-03 | 2.1724E-05 |
| 3 | 0.3268 | 2.0313E-03 | -9.5916E-03 | -2.4081E-03 | -1.0379E-02 | 0 |
| 4 | 1.818 | 1.6921E-02 | -4.383E-04 | -2.2111E-02 | -6.3648E-03 | 0 |
| 5 | 20.038 | -1.0556E-02 | -1.158E-02 | -1.6975E-02 | -2.823E-03 | 0 |
| 6 | -18.7054 | 1.1054E-02 | -1.0891E-02 | -2.222E-03 | -6.1912E-03 | 0 |
| 8 | 0.6978 | -5.5083E-03 | 3.299E-03 | 0 | 0 | 0 |
| 9 | 1.4705 | -2.7053E-02 | 2.2625E-02 | 9.2111E-03 | -2.978E-03 | 0 |
| 10 | -50.4459 | -1.2615E-01 | 3.3542E-02 | -1.8648E-02 | -1.1563E-02 | 0 |
| 11 | -7.5312 | -5.3907E-02 | 5.8428E-02 | -2.4414E-02 | -2.3524E-04 | 0 |
| 12 | -11.1573 | 2.1277E-03 | 1.3774E-02 | -1.9614E-03 | -3.3607E-03 | 0 |
| 13 | -3.692 | -3.7354E-02 | -2.1428E-02 | 2.385E-03 | 2.1489E-03 | 0 |
| 14 | 9.718 | -6.0284E-02 | -6.1189E-02 | 1.037E-02 | 3.9951E-03 | 0 |
| 15 | 0 | -9.8888E-02 | 1.1824E-02 | -6.8139E-04 | 5.0016E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.17 | mm | 0.0156 | printed | TABLE-US-00023 or the text next to it |
| ih | image height of the chief ray, magnitude | 75 deg | 2 | mm | 0.04 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Five r^8 terms of the table are negative numbers printed as positive ones: 65536 units of the last
  place too large (4.8692E-06, 4.1455E-03, 4.8561E-02, 4.6888E-02 and 4.5926E-03 for surfaces 1, 3,
  5, 10 and 12). They are put right here. Only so do the rays of the whole field meet, and the
  neighbouring examples have nearly the same numbers.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7, 1.667 for 1.67 / 20.4
  the focal length is 1.173 mm and the rays meet; with the printed ones it is 1.16 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
