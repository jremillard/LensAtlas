# Wide-angle lens, 6 elements, 1.059 mm, f/2.03

- lens: US10877251B2/table-5
- source: US10877251B2
- example: Table 3-1, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.059
- f_number: 2.03
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.059 mm at f/2.03, with a half field of 88 degrees.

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
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.619 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.500 | 2.103 | air |  |
| 3 | 40.000 | 0.75 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.295 | 1.176 | air | asphere |
| 5 | 57.933 | 1.1 | 1.64 / 23.5 | element 3, asphere |
| 6 | -4.573 | 0.2 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 7.129 | 1.2 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.217 | 0.2 | air | asphere |
| 10 | -4.509 | 0.6 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.657 | 0.2 | air | asphere |
| 12 | 2.472 | 1.45 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.754 | 1.109 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.47E-02 | -1.5543E-02 | -3.8971E-04 | 1.9645E-04 |
| 4 | 0 | 1.298E-01 | 1.2424E-01 | -3.5824E-02 | -5.3659E-02 |
| 5 | 0 | 6.5869E-02 | -4.7075E-02 | 5.945E-02 | -3.4737E-02 |
| 6 | 0 | 2.6302E-02 | 1.6872E-03 | -5.1524E-02 | 1.5749E-02 |
| 8 | 0 | -3.0981E-02 | -7.9893E-02 | 9.6587E-03 | -2.3321E-01 |
| 9 | 0 | 4.9512E-02 | -4.4215E-02 | 2.5688E-02 | -1.0969E-02 |
| 10 | 0 | -1.9052E-01 | 2.9301E-02 | 5.3296E-03 | 1.1495E-02 |
| 11 | 0 | -2.1943E-01 | 7.1252E-02 | -2.2302E-02 | 1.7949E-03 |
| 12 | 0 | -2.9702E-03 | -8.9736E-03 | 6.5314E-03 | -1.2083E-03 |
| 13 | 0 | 5.3038E-02 | 2.7086E-02 | -7.9907E-04 | 4.1798E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.059 | mm | 0.00424 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
