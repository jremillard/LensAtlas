# Miniature camera lens, 6 elements, 5.2 mm, f/2.4

- lens: US10901184B2/example-2
- source: US10901184B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.4
- half_field_deg: 26.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.2 mm at f/2.4, with a
half field of 26.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 26.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4381 | 0.6675 | 1.546 / 56.114 | element 1, asphere |
| 2 | 11.5422 | 0.149 | air | asphere |
| 3 | -86.7587 | 0.23 | 1.667 / 20.353 | element 2, asphere |
| 4 | 4.6579 | 0.176 | air | asphere |
| 5 | 3.8452 | 0.23 | 1.644 / 23.517 | element 3, asphere |
| 6 | 2.6767 | 0.4928 | air | asphere |
| 7 | 26.6385 | 0.3984 | 1.644 / 23.517 | element 4, asphere |
| 8 | -11.8563 | 0.5771 | air | asphere |
| 9 | -4.4041 | 0.35 | 1.546 / 56.114 | element 5, asphere |
| 10 | -4.2759 | 0.3362 | air | asphere |
| 11 | 15.8023 | 0.4 | 1.536 / 55.650 | element 6, asphere |
| 12 | 2.5072 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 14 | infinity | 0.2897 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.792023 | 3.0023E-02 | 2.7812E-02 | -1.0129E-01 | 3.10506E-01 | -5.14924E-01 | 4.82475E-01 | -2.34836E-01 | 4.4612E-02 | 0 |
| 2 | 0.231531 | -6.62E-03 | 9.737E-03 | 1.8704E-02 | -5.1355E-02 | 9.3215E-02 | -1.10518E-01 | 5.5977E-02 | -9.707E-03 | 0 |
| 3 | 0.749825 | 4.5E-02 | 5.582E-03 | 4.4999E-02 | -1.7357E-02 | -2.6253E-02 | 2.3966E-02 | -2.8321E-02 | 1.9656E-02 | 0 |
| 4 | 0.911982 | 1.5563E-02 | 4.5E-02 | 4.5E-02 | 4.5E-02 | 5.758E-03 | -4.5E-02 | -4.5E-02 | 1.07E-01 | 0 |
| 5 | 0 | -2.27531E-01 | 9.234E-02 | 1.59495E-01 | -3.7518E-02 | -1.33757E-01 | 9.951E-02 | -2.637E-02 | 2.45E-03 | 0 |
| 6 | 0 | -1.83493E-01 | 1.5488E-01 | 2.7769E-02 | 1.8777E-01 | -3.47773E-01 | 2.04436E-01 | -5.1954E-02 | 4.923E-03 | 0 |
| 7 | -0.3275 | -1.19145E-01 | 7.9453E-02 | -2.36888E-01 | 6.06801E-01 | -6.36361E-01 | 3.36913E-01 | -9.3673E-02 | 1.0954E-02 | 0 |
| 8 | 0.868247 | -1.30748E-01 | 7.1995E-02 | -1.21672E-01 | 1.95872E-01 | -9.3224E-02 | -6.99E-03 | 1.3782E-02 | -2.339E-03 | 0 |
| 9 | -7.862036 | -9.1293E-02 | -2.82112E-01 | 6.32463E-01 | -8.04649E-01 | 7.20551E-01 | -4.09758E-01 | 1.24895E-01 | -1.5188E-02 | 0 |
| 10 | -3.748801 | -2.9846E-02 | -1.29297E-01 | 2.30979E-01 | -1.53612E-01 | 5.1642E-02 | -9.311E-03 | 8.59E-04 | -3.2E-05 | 0 |
| 11 | 16.029987 | -2.13774E-01 | 1.52238E-01 | -5.8845E-02 | 1.414E-02 | -2.092E-03 | 1.79E-04 | -8E-06 | 0 | 0 |
| 12 | -0.028228 | -2.57704E-01 | 1.91432E-01 | -1.23253E-01 | 5.6996E-02 | -1.8112E-02 | 3.798E-03 | -4.95E-04 | 3.6E-05 | -1E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.0208 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
