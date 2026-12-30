# Miniature camera lens, 7 elements, 2.09 mm, f/2.03

- lens: US11067777B2/table-2
- source: US11067777B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.03
- half_field_deg: 78.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 2.09 mm at f/2.03, with a half field
of 78.1 degrees.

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
- Half field: 78.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.5718 | 0.22 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.3170 | 1.8738 | air | asphere |
| 3 | 1.6290 | 0.3036 | 1.55 / 64.1 | element 2, asphere |
| 4 | 2.5075 | 0.3225 | air | asphere |
| 5 | -5.4550 | 0.2395 | 1.67 / 20.4 | element 3, asphere |
| 6 | -11.3444 | 0.1572 | air | asphere |
| 7 | infinity | -0.1372 | air | stop |
| 8 | 2.4741 | 0.5225 | 1.55 / 64.1 | element 4, asphere |
| 9 | -2.7120 | 0.5981 | air | asphere |
| 10 | 8.7456 | 0.2789 | 1.67 / 20.4 | element 5, asphere |
| 11 | 3.5669 | 0.2397 | air | asphere |
| 12 | 5.7376 | 1.4125 | 1.54 / 55.7 | element 6, asphere |
| 13 | -1.7439 | 0.4062 | air | asphere |
| 14 | -2.1280 | 0.22 | 1.67 / 20.4 | element 7, asphere |
| 15 | 6.7708 | 0.8426 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -45.0452 | 1.3864E-03 | -7.4957E-05 | -1.5006E-05 | 1.5003E-06 | -3.565E-08 |
| 2 | -0.7373 | 3.8141E-05 | 7.5954E-03 | -3.4409E-04 | 5.9189E-04 | 2.1724E-05 |
| 3 | 0.0834 | -9.0162E-03 | -7.0529E-03 | -1.1214E-03 | -1.3471E-02 | 0 |
| 4 | 1.0176 | 7.9493E-03 | -3.2887E-03 | -1.6119E-02 | -1.3241E-02 | 0 |
| 5 | 10.1271 | -7.4821E-03 | -1.3155E-02 | -1.998E-02 | 5.5687E-03 | 0 |
| 6 | -73.4578 | 6.9096E-03 | -1.0848E-02 | 2.6126E-03 | -7.6284E-03 | 0 |
| 8 | 0.9335 | -5.984E-03 | 6.2424E-03 | 0 | 0 | 0 |
| 9 | 0.9389 | -1.7361E-02 | 1.1947E-02 | 1.5103E-02 | -3.4832E-03 | 0 |
| 10 | -99 | -1.1023E-01 | 3.2461E-02 | -1.6562E-02 | -1.2644E-02 | 0 |
| 11 | -22.4596 | -6.7863E-02 | 5.6271E-02 | -2.658E-02 | 4.4967E-03 | 0 |
| 12 | -75.0202 | -1.6919E-02 | 3.3976E-03 | 1.7396E-03 | -6.8528E-04 | 0 |
| 13 | -3.5764 | -7.9257E-03 | -1.2379E-02 | 1.8225E-04 | 3.1185E-04 | 0 |
| 14 | 0.2456 | 7.0751E-03 | -3.0994E-02 | 1.0029E-02 | -7.4032E-04 | 0 |
| 15 | 0 | -5.4507E-02 | 6.2363E-03 | -1.5055E-04 | -1.9691E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.0399 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 3.5 mm as image height at the edge of the field. The chief ray at the half field
  lands at 3.204 mm.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (2.057 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
