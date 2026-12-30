# Miniature camera lens, 4 elements, 3.967 mm, f/2.42

- lens: US9507122B2/example-5
- source: US9507122B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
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
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength of 520 nm, first order. At another wavelength λ the path
  is that times λ / 520 nm. A negative C2 focuses. The patent numbers the terms B1 to B7.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.504 | 0.794 | 1.5346 / 56.16 | element 1, stop, asphere |
| 2 | -8.281 | 0.031 | air | asphere, diffractive |
| 3 | -8.284 | 0.281 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 4.195 | 0.687 | air | asphere |
| 5 | -2.003 | 0.98 | 1.5441 / 55.98 | element 3, asphere |
| 6 | -0.773 | 0.135 | air | asphere |
| 7 | -31 | 0.401 | 1.5346 / 56.16 | element 4, asphere, diffractive |
| 8 | 0.94 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.655 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.949 | 1.717E-01 | -1.248E-01 | 1.240E-01 | -1.016E-01 | 0 | 0 | 0 |
| 2 | 0 | 1.810E-01 | -6.109E-01 | 3.696E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | 2.741E-01 | -5.900E-01 | 2.700E-01 | 1.295E-01 | 0 | 0 | 0 |
| 4 | 19.2 | 1.397E-01 | -7.941E-02 | -1.511E-01 | 2.615E-01 | -1.088E-01 | 0 | 0 |
| 5 | 3.651 | 3.140E-02 | -1.737E-01 | 4.857E-01 | -1.038E+00 | 1.285E+00 | -8.581E-01 | 2.161E-01 |
| 6 | -4.144 | -2.218E-01 | 1.856E-01 | -1.557E-01 | 6.046E-02 | -1.581E-02 | 6.482E-03 | -2.860E-03 |
| 7 | 0 | -7.888E-02 | 1.694E-02 | -9.883E-04 | -6.544E-05 | 0 | 0 | 0 |
| 8 | -8.087 | -9.184E-02 | 4.153E-02 | -1.651E-02 | 4.355E-03 | -7.499E-04 | 7.590E-05 | -3.535E-06 |

Diffractive surfaces:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.594E-03 | -6.041E-03 | 1.146E-02 | 2.446E-02 | -5.135E-02 | 1.861E-02 | -7.880E-05 |
| 7 | -3.451E-04 | 8.184E-05 | -3.433E-05 | -5.371E-06 | -7.381E-07 | -9.311E-08 | -8.229E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.967 | mm | 0.0159 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The diffractive surface has power. A calculation that leaves it out gives other values for `f`.
