# Miniature camera lens, 7 elements, 1.04 mm, f/1.34

- lens: US11067777B2/table-8
- source: US11067777B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 1.34
- half_field_deg: 63.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.04 mm at f/1.34, with a half field
of 63.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.34 (focal length divided by entrance pupil diameter).
- Half field: 63.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2609 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 0.8005 | 1.7623 | air | asphere |
| 3 | 2.9758 | 0.2172 | 1.55 / 64.1 | element 2, asphere |
| 4 | 4.9408 | 0.3781 | air | asphere |
| 5 | -7.9388 | 0.244 | 1.67 / 20.4 | element 3, asphere |
| 6 | -9.7342 | 0.2706 | air | asphere |
| 7 | infinity | -0.1689 | air | stop |
| 8 | 2.2072 | 0.5935 | 1.56 / 60.6 | element 4, asphere |
| 9 | -2.7422 | 0.4106 | air | asphere |
| 10 | 2.4442 | 0.26 | 1.67 / 20.4 | element 5, asphere |
| 11 | 0.9393 | 0.0474 | air | asphere |
| 12 | 1.3511 | 0.8952 | 1.64 / 56.9 | element 6, asphere |
| 13 | -1.5016 | 0.2463 | air | asphere |
| 14 | -3.9863 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 15 | 5.0304 | 0.8438 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.9374 | -9.867E-04 | -2.5531E-04 | -1.0084E-05 | 4.1818E-06 | -3.565E-08 |
| 2 | -0.8038 | 3.0718E-02 | 5.4729E-03 | 5.0585E-03 | 2.2682E-04 | 2.1724E-05 |
| 3 | -1.0064 | -9.0182E-03 | -1.64E-02 | -5.197E-03 | -6.9776E-04 | 0 |
| 4 | 10.931 | 1.1003E-02 | -8.575E-03 | -1.4601E-02 | -1.2939E-04 | 0 |
| 5 | 14.8354 | -7.3383E-03 | -2.0118E-02 | -3.0489E-02 | -7.561E-03 | 0 |
| 6 | 1.2772 | 5.4023E-03 | -1.9648E-02 | -1.3795E-02 | -8.8604E-05 | 0 |
| 8 | 0.7404 | -6.4492E-03 | 3.2132E-03 | 0 | 0 | 0 |
| 9 | 1.7386 | -3.4604E-02 | 3.7423E-02 | 4.1085E-03 | -4.8588E-03 | 0 |
| 10 | -58.1474 | -1.3988E-01 | 2.981E-02 | -1.8757E-02 | -2.4149E-02 | 0 |
| 11 | -9.7478 | -6.721E-02 | 5.802E-02 | -1.6165E-02 | 4.2405E-03 | 0 |
| 12 | -15.9395 | 8.8915E-03 | 1.682E-02 | 3.3556E-04 | 3.1095E-03 | 0 |
| 13 | -3.0517 | -1.2747E-02 | -2.6313E-02 | -1.5341E-03 | 4.2679E-03 | 0 |
| 14 | 8.7406 | -6.4345E-02 | -7.3099E-02 | 4.0312E-03 | 1.8192E-03 | 0 |
| 15 | 0 | -7.9815E-02 | -7.582E-03 | 3.5917E-04 | 1.0549E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.0194 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 63.1 deg | 1.5 | mm | 0.03 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 55.7, 1.667 for 1.67 / 20.4
  the focal length is 1.046 mm and the rays meet; with the printed ones it is 1.054 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
