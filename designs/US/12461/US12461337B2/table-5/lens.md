# Wide-angle lens, 5 elements, 2.75 mm, f/2

- lens: US12461337B2/table-5
- source: US12461337B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2
- half_field_deg: 53.63
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.75 mm at f/2, with a half field of
53.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 53.63 degrees.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2556 | 0.4962 | 1.64 / 20.4 | element 1, asphere |
| 2 | 1.5217 | 0.4921 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | -5.1686 | 0.8103 | 1.76 / 49.6 | element 2, asphere |
| 5 | -1.8560 | 0.1 | air | asphere |
| 6 | 15.3674 | 0.74 | 1.64 / 20.4 | element 3, asphere |
| 7 | -4.1171 | 0.4925 | air | asphere |
| 8 | -1.7725 | 0.4 | 1.64 / 20.4 | element 4, asphere |
| 9 | -3.6050 | 0.2397 | air | asphere |
| 10 | 1.4391 | 0.8446 | 1.64 / 20.4 | element 5, asphere |
| 11 | 1.3708 | 0.4697 | air | asphere |
| 12 | infinity | 0.21 | 1.51 / 64.2 | filter or cover glass |
| 13 | infinity | 0.459388 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.6663 | 6.5474E-02 | -4.2246E-02 | 3.7893E-02 | -4.0535E-02 | 2.4446E-02 | -7.3105E-03 | 1.9175E-04 | 0 | 0 |
| 2 | -3.6045 | 1.1934E-01 | -7.8578E-02 | 8.1435E-02 | -2.5424E-01 | 3.1562E-01 | -3.6085E-01 | 1.5183E-01 | 0 | 0 |
| 4 | 0 | -1.0058E-01 | -1.3747E+00 | 2.2022E+01 | -2.086E+02 | 1.1745E+03 | -4.038E+03 | 8.3066E+03 | -9.3906E+03 | 4.486E+03 |
| 5 | 1.2365 | -8.9777E-02 | 1.8074E-01 | -3.8587E-01 | 5.2925E-01 | -1.3622E-01 | -9.1911E-01 | 1.6501E+00 | -1.1693E+00 | 3.1178E-01 |
| 6 | -90 | -8.4066E-02 | 2.1878E-01 | -4.6649E-01 | 7.3644E-01 | -8.853E-01 | 7.3092E-01 | -3.7227E-01 | 1.0483E-01 | -1.2545E-02 |
| 7 | 5.593 | -3.7483E-02 | 4.1E-02 | -1.2455E-01 | 1.6945E-01 | -2.3328E-01 | 2.42E-01 | -1.462E-01 | 4.6393E-02 | -6.0219E-03 |
| 8 | 0.1061 | -1.5208E-02 | 5.8218E-01 | -1.4422E+00 | 2.4991E+00 | -3.1219E+00 | 2.5768E+00 | -1.2912E+00 | 3.5391E-01 | -4.0747E-02 |
| 9 | -14.6857 | -5.4274E-01 | 1.5964E+00 | -3.0277E+00 | 4.3068E+00 | -4.3655E+00 | 2.9813E+00 | -1.2897E+00 | 3.1959E-01 | -3.4704E-02 |
| 10 | -9.5809 | -2.6056E-01 | 3.9709E-01 | -5.3498E-01 | 5.1849E-01 | -3.4766E-01 | 1.5405E-01 | -4.2477E-02 | 6.612E-03 | -4.4792E-04 |
| 11 | -0.6405 | -3.0023E-01 | 2.2866E-01 | -1.7347E-01 | 1.0055E-01 | -4.2002E-02 | 1.1948E-02 | -2.1768E-03 | 2.2769E-04 | -1.0389E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.0212 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 53.63 deg | 2.5 | mm | 0.05 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.605 for the last distance. There the rays do not meet: they come together
  0.4594 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (2.735 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12.
