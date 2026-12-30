# Wide-angle lens, 6 elements, 1.042 mm, f/2.05

- lens: US10838178B2/table-3
- source: US10838178B2
- example: Table 2-1, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.042
- f_number: 2.05
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.042 mm at f/2.05, with a half field of 88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.882 | 1.3 | 1.65844 / 50.86 | element 1 |
| 2 | 3.500 | 1.256 | air |  |
| 3 | 62.479 | 0.8 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.548 | 1.28 | air | asphere |
| 5 | -3.960 | 1.5 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.625 | 0.673 | air | asphere |
| 7 | infinity | 0.652 | air | stop |
| 8 | 2.332 | 1.25 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.591 | 0.147 | air | asphere |
| 10 | -1.865 | 0.7 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.748 | 0.115 | air | asphere |
| 12 | 2.693 | 1.25 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.950 | 0.81 | air | asphere |
| 14 | infinity | 1 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.6009E-02 | -4.0152E-03 | 1.8167E-04 | 7.9163E-06 |
| 4 | 0 | -1.9073E-02 | 2.1068E-02 | -2.074E-02 | 1.64E-03 |
| 5 | 0 | -5.1692E-02 | -4.3777E-03 | 1.1309E-02 | -3.0211E-03 |
| 6 | 0 | -2.1355E-02 | 2.0593E-02 | -8.971E-03 | 1.5518E-03 |
| 8 | 0 | -1.0676E-02 | -9.9704E-04 | 3.5557E-03 | -4.5571E-03 |
| 9 | 0 | 4.371E-02 | -3.6855E-03 | 5.495E-04 | 1.3683E-04 |
| 10 | 0 | -1.7896E-02 | 2.0908E-02 | -2.7144E-02 | 1.0597E-02 |
| 11 | 0 | -1.9367E-02 | -2.3874E-03 | 6.6277E-04 | -3.2447E-04 |
| 12 | 0 | -6.5217E-03 | 1.4105E-03 | 8.7606E-05 | 1.6648E-04 |
| 13 | 0 | 4.8694E-02 | 1.3798E-02 | -3.2418E-03 | 1.197E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.042 | mm | 0.00417 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A6 of surface 12 is 1.4105E-03, the patent text has 1.4105E-05. Only so do the
  rays of the whole field meet; example 1 has 2.3169E-03 there.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
