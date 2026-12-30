# Wide-angle lens, 5 elements, 1.75 mm, f/2.28

- lens: US11500182B2/example-3
- source: US11500182B2
- example: Example 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.75
- f_number: 2.28
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.75 mm at f/2.28, with a half field
of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.28 (focal length divided by entrance pupil diameter).
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8701 | 0.3481 | 1.661 / 20.353 | element 1, asphere |
| 2 | 1.5466 | 0.5749 | air | asphere |
| 3 | 10.2832 | 0.5834 | 1.544 / 56.113 | element 2, asphere |
| 4 | -1.4184 | 0.1052 | air | asphere |
| 5 | 2.8627 | 0.23 | 1.661 / 20.353 | element 3, asphere |
| 6 | 1.8154 | 0.1086 | air | asphere |
| 7 | 74.0595 | 0.95 | 1.544 / 56.113 | element 4, asphere |
| 8 | -0.7222 | 0.03 | air | asphere |
| 9 | 1.3105 | 0.3556 | 1.661 / 20.353 | element 5, asphere |
| 10 | 0.5525 | 0.3592 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.197 | filter or cover glass |
| 12 | infinity | 0.6386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.46228E-01 | -9.1476E-02 | -2.7202E-02 | 1.56316E-01 | -1.12267E-01 | 2.1039E-02 | 0 |
| 2 | 0 | 4.77183E-01 | 1.26439E-01 | 3.18774E-01 | -3.522727E+00 | 1.4846437E+01 | -1.6241587E+01 | 0 |
| 3 | -96.80463 | -2.14778E-01 | 1.3139E-02 | -4.923829E+00 | 2.1048482E+01 | -4.236313E+01 | -9.824457E+00 | 0 |
| 4 | 1.91204 | -6.1836E-01 | 2.565187E+00 | -9.702858E+00 | 2.3019022E+01 | -3.1387772E+01 | 1.5776506E+01 | 0 |
| 5 | 0 | -8.94138E-01 | 2.419177E+00 | -5.702367E+00 | 9.507186E+00 | -9.089895E+00 | 3.671254E+00 | 0 |
| 6 | -1.55644 | -3.75929E-01 | 6.18328E-01 | -8.29356E-01 | 7.98591E-01 | -4.9798E-01 | 1.34589E-01 | 0 |
| 7 | 99 | 2.83148E-01 | -6.13361E-01 | 1.057906E+00 | -1.108043E+00 | 6.58226E-01 | -1.67942E-01 | 0 |
| 8 | -0.77008 | 6.62606E-01 | -1.302372E+00 | 2.207116E+00 | -2.301321E+00 | 1.410241E+00 | -3.52595E-01 | 0 |
| 9 | 0 | -7.38227E-01 | 5.87993E-01 | -9.51832E-01 | 1.279264E+00 | -1.108475E+00 | 5.22214E-01 | -1.02222E-01 |
| 10 | -3.63303 | -2.71495E-01 | 1.91432E-01 | -9.8564E-02 | 3.1833E-02 | -6.221E-03 | 6.45E-04 | -2.7E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.75 | mm | 0.007 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- A14 of surface 9 is printed as -0.522214. With the plus sign the rays meet within 0.001 mm up to
  50 degrees, with the minus sign not beyond 20 degrees, and example 4 has +0.647 there.
- Stop: the patent says that the stop is between the first and the second lens and prints no
  distance. It is taken at the first surface of the second lens.
