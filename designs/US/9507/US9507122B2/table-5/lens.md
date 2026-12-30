# Miniature camera lens, 4 elements, 3.967 mm, f/2.42

- lens: US9507122B2/table-5
- source: US9507122B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.967
- f_number: 2.42
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.967 mm at f/2.42, with a half field of 35.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... + C14 r¹⁴ in mm at the
  design wavelength of 520 nm, first order. A negative C2 focuses. The patent calls the coefficients
  B2 to B14.

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.42 (focal length divided by entrance pupil diameter).
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.504 | 0.794 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -8.281 | 0.031 | air | asphere, diffractive |
| 3 | -8.284 | 0.281 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 4.195 | 0.687 | air | asphere |
| 5 | -2.003 | 0.98 | 1.5441 / 55.98 | element 3, asphere |
| 6 | -0.773 | 0.135 | air | asphere |
| 7 | -31.000 | 0.401 | 1.5346 / 56.16 | element 4, asphere, diffractive |
| 8 | 0.940 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.20 | filter or cover glass |
| 10 | infinity | 0.655 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.949 | 1.717E-01 | -1.248E-01 | 1.24E-01 | -1.016E-01 | 0 | 0 | 0 |
| 2 | 0 | 1.81E-01 | -6.109E-01 | 3.696E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | 2.741E-01 | -5.9E-01 | 2.7E-01 | 1.295E-01 | 0 | 0 | 0 |
| 4 | 19.2 | 1.397E-01 | -7.941E-02 | -1.511E-01 | 2.615E-01 | -1.088E-01 | 0 | 0 |
| 5 | 3.651 | 3.14E-02 | -1.737E-01 | 4.857E-01 | -1.038E+00 | 1.285E+00 | -8.581E-01 | 2.161E-01 |
| 6 | -4.144 | -2.218E-01 | 1.856E-01 | -1.557E-01 | 6.046E-02 | -1.581E-02 | 6.482E-03 | -2.86E-03 |
| 7 | 0 | -7.888E-02 | 1.694E-02 | -9.883E-04 | -6.544E-05 | 0 | 0 | 0 |
| 8 | -8.087 | -9.184E-02 | 4.153E-02 | -1.651E-02 | 4.355E-03 | -7.499E-04 | 7.59E-05 | -3.535E-06 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.594E-03 | -6.041E-03 | 1.146E-02 | 2.446E-02 | -5.135E-02 | 1.861E-02 | -7.88E-05 |
| 7 | -3.451E-04 | 8.184E-05 | -3.433E-05 | -5.371E-06 | -7.381E-07 | -9.311E-08 | -8.229E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.967 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.8 deg | 2.872 | mm | 0.0574 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
