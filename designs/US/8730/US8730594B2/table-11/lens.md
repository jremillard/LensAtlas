# Miniature camera lens, 4 elements, 3.604 mm, f/2.588

- lens: US8730594B2/table-11
- source: US8730594B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.604
- f_number: 2.588
- half_field_deg: 32.32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 3.604 mm at
f/2.59, with a half field of 32.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3156 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.490339 | 0.6614 | 1.534622 / 56.1603 | element 1, asphere |
| 3 | -2.324958 | 0.03 | air | asphere |
| 4 | -4.042434 | 0.3 | 1.583716 / 30.1305 | element 2, asphere |
| 5 | 2.201408 | 0.701 | air | asphere |
| 6 | -1.583639 | 0.5085 | 1.544135 / 55.9763 | element 3, asphere |
| 7 | -0.751247 | 0.1164 | air | asphere |
| 8 | -42.74573 | 0.4374 | 1.534622 / 56.1603 | element 4, asphere |
| 9 | 1.271466 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.4 | 1.516798 / 64.1983 |  |
| 13 | infinity | 0.4494938 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.3658E-02 | 4.84639E-02 | -2.25074E-01 | 2.707781E-01 | -4.33202E-01 | 2.50519E-01 | 0 |
| 3 | 0 | 3.284626E-01 | -9.13849E-01 | 1.0778441E+00 | -9.85615E-01 | 7.073337E-01 | 0 | 0 |
| 4 | 0 | 3.446185E-01 | -8.51097E-01 | 4.262523E-01 | 9.950231E-01 | -1.007192E+00 | 3.421772E-01 | 0 |
| 5 | 0 | 6.52949E-02 | -5.086E-02 | -1.46686E-01 | 4.46358E-01 | 5.34493E-02 | -4.72957E-01 | 1.83748E-01 |
| 6 | 0 | -1.88147E-01 | 3.436735E-01 | -3.35366E-01 | 6.48112E-02 | 4.677363E-01 | -4.15341E-01 | 0 |
| 7 | -0.988826 | 2.827855E-01 | -3.9066E-01 | 3.75454E-01 | -7.3769E-02 | -6.741E-03 | -7.921E-03 | 0 |
| 8 | 0 | -1.5208E-02 | -4.987E-03 | 3.9201E-03 | -6.52E-04 | 0 | 0 | 0 |
| 9 | -10.47395 | -1.13765E-01 | 5.79687E-02 | -2.7291E-02 | 6.6793E-03 | -7.1E-04 | 0 | 0 |
| 13 | 1.0778441 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.604 | mm | 0.0144 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
