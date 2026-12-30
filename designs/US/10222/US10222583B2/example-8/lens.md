# Wide-angle lens, 3 elements, 0.64 mm, f/2.76

- lens: US10222583B2/example-8
- source: US10222583B2
- example: Example 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.64
- f_number: 2.76
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Micro imaging system, imaging
apparatus and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length is
0.64 mm at f/2.76, with a half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.76 (focal length divided by entrance pupil diameter).
- Half field: 57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.260 | 1.645 | 1.534 / 55.9 | element 1, asphere |
| 2 | -1.506 | 0.686 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 1.090 | 0.511 | 1.544 / 56.0 | element 2, asphere |
| 5 | -0.228 | 0.071 | air | asphere |
| 6 | -0.257 | 0.2 | 1.639 / 23.5 | element 3, asphere |
| 7 | -1.711 | 0.2 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.117 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -8.9858 | 6.3348E-02 | -1.8573E-02 | 2.8706E-03 | -2.2077E-04 | 6.9965E-06 |
| 2 | -23.224 | 2.4219E-01 | -9.3895E-02 | 3.8686E-02 | -1.8527E-01 | 1.8539E-01 |
| 4 | -6.0319 | -1.7447E+00 | 1.1304E+01 | -2.3356E+02 | -3.9178E+03 | 3.7261E+04 |
| 5 | -0.74618 | 1.7655E+01 | -1.9245E+02 | 1.262E+03 | -3.9123E+03 | 2.6279E+03 |
| 6 | -1.4085 | 2.0282E+01 | -3.284E+02 | 1.8996E+03 | -4.6843E+03 | 4.9005E+03 |
| 7 | 7.7767 | 5.8881E+00 | -6.067E+01 | 2.7881E+02 | -6.679E+02 | 7.2639E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.64 | mm | 0.00719 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
