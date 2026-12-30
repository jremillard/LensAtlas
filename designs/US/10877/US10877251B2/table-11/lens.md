# Wide-angle lens, 6 elements, 1.212 mm, f/2.03

- lens: US10877251B2/table-11
- source: US10877251B2
- example: Table 6-1, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.212
- f_number: 2.03
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.212 mm at f/2.03, with a half field of 88 degrees.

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
| 1 | 14.635 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.300 | 2.15 | air |  |
| 3 | 59.015 | 0.7 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.505 | 1.239 | air | asphere |
| 5 | 170.395 | 1.1 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.358 | 0.6 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 4.696 | 1 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.322 | 0.1 | air | asphere |
| 10 | -2.020 | 0.6 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.813 | 0.1 | air | asphere |
| 12 | 2.068 | 1.72 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.815 | 1.537 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.1497E-02 | -1.5625E-02 | 2.2025E-03 | -1.1031E-04 | 0 |
| 4 | -0.59384 | 9.0286E-02 | 3.3391E-02 | -2.5722E-02 | 2.7371E-03 | 0 |
| 5 | 0 | 1.9561E-02 | 9.3475E-04 | -2.5432E-03 | -2.4956E-03 | 0 |
| 6 | 0 | 7.2756E-03 | 5.7725E-03 | -1.4023E-02 | 4.2448E-03 | 0 |
| 8 | 0 | 9.6009E-03 | -1.2195E-02 | 9.9662E-03 | -1.613E-03 | 0 |
| 9 | 0 | 1.4833E-01 | 4.9579E-02 | -8.4333E-02 | 4.7589E-02 | 0 |
| 10 | 0 | 3.4507E-03 | 1.1315E-01 | -1.0935E-01 | 3.2839E-02 | 0 |
| 11 | 0 | -1.5926E-01 | 8.8791E-02 | -3.2109E-02 | 3.4126E-03 | 0 |
| 12 | 0 | -9.0759E-02 | 1.2525E-02 | 3.672E-03 | -1.355E-03 | 0 |
| 13 | -0.43112 | 2.0741E-02 | -4.3675E-03 | 2.2668E-03 | -1.9499E-03 | 5.428E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.212 | mm | 0.00485 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
