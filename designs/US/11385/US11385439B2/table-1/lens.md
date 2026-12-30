# Miniature camera lens, 5 elements, 5.42 mm

- lens: US11385439B2/table-1
- source: US11385439B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.42
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
set". It has 5 elements and 10 aspheric surfaces. The focal length is 5.42 mm, with a half field of
23.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3704 | 0.9006 | 1.55 / 56.1 | element 1, asphere |
| 2 | -7.3633 | 0.019 | air | asphere |
| 3 | infinity | 0.1225 | air | stop |
| 4 | 14.7518 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 5 | 1.9484 | 0.2977 | air | asphere |
| 6 | -6.8375 | 0.22 | 1.55 / 56.1 | element 3, asphere |
| 7 | 15.1936 | 1.1807 | air | asphere |
| 8 | -4.6989 | 0.6255 | 1.67 / 20.4 | element 4, asphere |
| 9 | -2.6707 | 0.0886 | air | asphere |
| 10 | -3.3295 | 0.32 | 1.54 / 55.7 | element 5, asphere |
| 11 | 14.6980 | 0.3057 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.4396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.3E-04 | -2.586E-02 | 7.9973E-02 | -1.6114E-01 | 1.5209E-01 | -2.998E-02 | -7.448E-02 | 6.4394E-02 | -1.698E-02 |
| 2 | 0 | 3.3555E-02 | 1.9017E-01 | -1.0657E+00 | 3.3949E+00 | -6.9842E+00 | 9.2096E+00 | -7.5102E+00 | 3.445E+00 | -6.7984E-01 |
| 4 | 0 | -1.0594E-01 | 6.8974E-01 | -2.3494E+00 | 7.2008E+00 | -1.6344E+01 | 2.487E+01 | -2.3851E+01 | 1.3039E+01 | -3.0975E+00 |
| 5 | 0 | -1.4777E-01 | 1.1003E+00 | -3.9469E+00 | 1.6203E+01 | -4.0525E+01 | 5.0603E+01 | -1.7194E+00 | -6.4337E+01 | 4.9942E+01 |
| 6 | 0 | 2.336E-01 | -2.7686E-01 | 5.7202E+00 | -3.7152E+01 | 1.392E+02 | -3.22E+02 | 4.5205E+02 | -3.5312E+02 | 1.1817E+02 |
| 7 | 0 | 3.005E-01 | 4.9636E-01 | -3.8369E+00 | 2.264E+01 | -9.0624E+01 | 2.2706E+02 | -3.4322E+02 | 2.8563E+02 | -1.0011E+02 |
| 8 | 0 | 2.252E-03 | 5.399E-02 | -2.3697E-01 | 3.915E-01 | -4.1028E-01 | 2.8488E-01 | -1.2734E-01 | 3.3435E-02 | -3.89E-03 |
| 9 | 0 | -5.68E-03 | -1.4E-02 | -5.621E-02 | 1.3809E-01 | -1.4142E-01 | 8.1588E-02 | -2.826E-02 | 5.642E-03 | -5E-04 |
| 10 | 0 | -1.8327E-01 | -9.059E-02 | 4.0253E-01 | -3.6767E-01 | 1.6414E-01 | -3.636E-02 | 2.421E-03 | 4.33E-04 | -6.4E-05 |
| 11 | 0 | -2.1777E-01 | 5.2162E-02 | 1.1949E-01 | -1.3662E-01 | 7.1713E-02 | -2.228E-02 | 4.194E-03 | -4.4E-04 | 2.01E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.42 | mm | 0.0217 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (5.423 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12.
