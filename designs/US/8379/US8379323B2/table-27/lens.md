# Miniature camera lens, 6 elements, 4.02 mm, f/2.4

- lens: US8379323B2/table-27
- source: US8379323B2
- example: Table 19, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- f_number: 2.4
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.02 mm at f/2.4, with a
half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.896240 | 0.586 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.781200 | -0.008 | air | asphere |
| 3 | infinity | 0.178 | air | stop |
| 4 | -5.527600 | 0.264 | 1.614 / 25.6 | element 2, asphere |
| 5 | 4.857100 | 0.434 | air | asphere |
| 6 | 53.614300 | 0.277 | 1.583 / 30.2 | element 3, asphere |
| 7 | -4.156500 | 0.213 | air | asphere |
| 8 | -1.853530 | 0.758 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.567880 | 0.15 | air | asphere |
| 10 | -2.753160 | 0.937 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.984530 | 0.4 | air | asphere |
| 12 | -0.997000 | 0.562 | 1.607 / 26.6 | element 6, asphere |
| 13 | -23.809500 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.877125 | 1.2836E-02 | 1.46034E-02 | -5.25766E-02 | 6.13042E-02 | -4.3266E-02 | -2.65743E-03 | 0 |
| 2 | -1 | -1.34306E-02 | 3.42553E-02 | -3.63518E-02 | -8.71745E-02 | 1.19766E-01 | -4.98156E-02 | 0 |
| 4 | -9.94625 | -4.21808E-02 | 1.89653E-01 | -2.25042E-01 | 1.46391E-01 | -1.05664E-01 | 8.44373E-02 | 0 |
| 5 | -1 | -6.48514E-02 | 1.32163E-01 | -9.31531E-02 | 2.97241E-03 | 3.10189E-02 | -5.02237E-04 | 0 |
| 6 | -1.11514 | -2.49968E-01 | 1.36002E-01 | -2.42581E-01 | 1.12859E-01 | -2.52004E-02 | 2.49946E-04 | 0 |
| 7 | -1 | -2.00438E-01 | 2.09963E-01 | -1.24098E-01 | 7.12914E-02 | -1.86069E-02 | -4.64107E-03 | 0 |
| 8 | -1 | -8.55085E-02 | 1.00109E-01 | 1.11046E-02 | -2.23439E-02 | 5.59714E-03 | -2.04299E-03 | 0 |
| 9 | -2.30166 | -8.84323E-03 | -2.30422E-02 | -9.12149E-03 | 1.17756E-03 | 2.03021E-03 | 0 | 0 |
| 10 | 0.640726 | -9.94433E-03 | 5.12169E-03 | 1.71985E-03 | 4.70577E-05 | -1.83282E-05 | 0 | 0 |
| 11 | -0.764281 | 1.08376E-01 | -4.20513E-02 | 3.38354E-02 | -1.08665E-02 | 1.30832E-03 | 2.31801E-05 | 0 |
| 12 | -2.17333 | 9.54478E-02 | -4.19814E-02 | 7.84309E-03 | -6.22936E-04 | 5.68403E-05 | -3.56301E-06 | -3.61882E-07 |
| 13 | -1 | 4.0617E-02 | -1.65135E-02 | 2.05698E-03 | 2.00931E-05 | -1.7104E-05 | -1.2661E-06 | 2.79655E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.0161 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
