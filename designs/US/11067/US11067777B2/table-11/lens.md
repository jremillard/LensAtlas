# Miniature camera lens, 7 elements, 2.11 mm, f/2.03

- lens: US11067777B2/table-11
- source: US11067777B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.03
- half_field_deg: 72.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 2.11 mm at f/2.03, with a half field
of 72.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 72.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.2453 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.2079 | 1.8678 | air | asphere |
| 3 | 1.6718 | 0.3134 | 1.55 / 64.1 | element 2, asphere |
| 4 | 2.5746 | 0.3149 | air | asphere |
| 5 | -5.5839 | 0.268 | 1.67 / 20.4 | element 3, asphere |
| 6 | -12.2470 | 0.161 | air | asphere |
| 7 | infinity | -0.142 | air | stop |
| 8 | 2.3856 | 0.551 | 1.55 / 64.1 | element 4, asphere |
| 9 | -2.7296 | 0.5635 | air | asphere |
| 10 | 5.0904 | 0.26 | 1.67 / 20.4 | element 5, asphere |
| 11 | 2.7874 | 0.3295 | air | asphere |
| 12 | 6.8995 | 1.2782 | 1.54 / 55.7 | element 6, asphere |
| 13 | -1.6911 | 0.3939 | air | asphere |
| 14 | -2.1459 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 15 | 6.8585 | 0.8408 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -15.7143 | 1.4937E-03 | -1.1693E-04 | -1.8411E-05 | 2.0288E-06 | -3.565E-08 |
| 2 | -0.7464 | -3.2329E-03 | 7.6079E-03 | -2.7588E-04 | 4.6373E-04 | 2.1724E-05 |
| 3 | 0.1046 | -7.6148E-03 | -7.9015E-03 | -6.8173E-04 | -1.1196E-02 | 0 |
| 4 | 0.9574 | 7.4919E-03 | -4.9231E-03 | -1.601E-02 | -1.1759E-02 | 0 |
| 5 | 10.9167 | -8.0901E-03 | -1.5741E-02 | -2.1667E-02 | 7.6736E-03 | 0 |
| 6 | -94.9612 | 6.9734E-03 | -1.245E-02 | 2.0846E-03 | -6.0933E-03 | 0 |
| 8 | 0.9452 | -6.2444E-03 | 5.944E-03 | 0 | 0 | 0 |
| 9 | 1.1908 | -2.1869E-02 | 1.9168E-02 | 1.5521E-02 | -5.0512E-03 | 0 |
| 10 | -99 | -1.137E-01 | 3.0064E-02 | -1.8145E-02 | -9.1474E-03 | 0 |
| 11 | -22.0533 | -7.1998E-02 | 5.6598E-02 | -2.547E-02 | 4.6465E-03 | 0 |
| 12 | -99 | -2.5884E-02 | 5.0096E-03 | 2.2823E-03 | -8.3308E-04 | 0 |
| 13 | -3.5365 | -8.6622E-03 | -1.1872E-02 | 3.9628E-04 | 4.655E-04 | 0 |
| 14 | 0.1774 | 8.97E-03 | -3.2449E-02 | 1.029E-02 | -7.7537E-04 | 0 |
| 15 | 0 | -5.4442E-02 | 6.113E-03 | -1.9948E-04 | -1.0546E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.0369 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 72.4 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7 the focal length is
  2.094 mm and the rays meet; with the printed ones it is 2.08 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
