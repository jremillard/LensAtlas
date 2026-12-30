# Miniature camera lens, 6 elements, 4.11 mm, f/1.97

- lens: US11187875B2/example-2
- source: US11187875B2
- example: Example 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 1.97
- half_field_deg: 41.61
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Telescopic optical
imaging system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.11 mm at f/1.97,
with a half field of 41.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.97 (focal length divided by entrance pupil diameter).
- Half field: 41.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4403 | 0.6343 | 1.546 / 56.11 | element 1, asphere |
| 2 | 6.0250 | 0.0519 | air | asphere |
| 3 | 31.3219 | 0.23 | 1.667 / 20.35 | element 2, asphere |
| 4 | 5.6099 | 0.2121 | air | asphere |
| 5 | 6.3042 | 0.3033 | 1.546 / 56.11 | element 3, asphere |
| 6 | 11.4156 | 0.3198 | air | asphere |
| 7 | -100.0127 | 0.26 | 1.667 / 20.35 | element 4, asphere |
| 8 | 15.5410 | 0.3349 | air | asphere |
| 9 | 12.3924 | 0.6026 | 1.656 / 21.53 | element 5, asphere |
| 10 | 5.4387 | 0.1 | air | asphere |
| 11 | 1.5788 | 0.5863 | 1.536 / 55.65 | element 6, asphere |
| 12 | 1.4217 | 0.6206 | air | asphere |
| 13 | infinity | 0.11 | 1.518 / 64.20 | filter or cover glass |
| 14 | infinity | 0.288 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.332 | -2E-03 | 6.3E-02 | -1.77E-01 | 2.33E-01 | -1.29E-01 | -2.6E-02 | 2.6E-02 | 0 |
| 2 | 0.979 | -5.1E-02 | -8.2E-02 | 2.72E-01 | -5.46E-01 | 5.86E-01 | -2.93E-01 | 4.8E-02 | 0 |
| 3 | -0.947 | -6E-03 | -6.8E-02 | 4.43E-01 | -8.9E-01 | 9.25E-01 | -3.7E-01 | 2.7E-02 | 0 |
| 4 | 1 | 1.8E-02 | 1.6E-01 | -6.29E-01 | 1.928E+00 | -3.155E+00 | 2.573E+00 | -6.9E-01 | 0 |
| 5 | -1 | -9.5E-02 | 2.81E-01 | -1.863E+00 | 5.673E+00 | -9.587E+00 | 8.297E+00 | -2.718E+00 | 0 |
| 6 | 0 | -5.2E-02 | -8.3E-02 | 3.51E-01 | -1.336E+00 | 2.496E+00 | -2.374E+00 | 9.7E-01 | 0 |
| 7 | 0.953 | -1.1E-01 | -1.57E-01 | 4.12E-01 | -1.39E-01 | -1.346E+00 | 2.52E+00 | -1.865E+00 | 5.14E-01 |
| 8 | 13.443 | -8.6E-02 | -2.71E-01 | 7.48E-01 | -1.007E+00 | 7.31E-01 | -2.66E-01 | 3.8E-02 | 0 |
| 9 | 2.121 | 8.4E-02 | -3.83E-01 | 4.85E-01 | -3.8E-01 | 1.6E-01 | -3.1E-02 | 2E-03 | 0 |
| 10 | -14.908 | -1.01E-01 | 2.7E-02 | 1.2E-02 | -1.9E-02 | 9E-03 | -2E-03 | 0 | 0 |
| 11 | -2.967 | -4.29E-01 | 2.54E-01 | -8.1E-02 | 2E-02 | -2E-03 | 0 | 0 | 0 |
| 12 | -1.009 | -3.22E-01 | 1.89E-01 | -8.2E-02 | 2E-02 | -5E-03 | 1E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Stop: the patent says that the stop is between the first and the second lens and prints no
  distance. It is taken at the first surface of the second lens.
