# Miniature camera lens, 6 elements, 3.407 mm, f/2.13

- lens: US9804364B2/example-15
- source: US9804364B2
- example: Example 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.407
- f_number: 2.13
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 3.407 mm at f/2.13, with a half field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.622 | 0.332 | 1.5348 / 55.66 | element 1, asphere |
| 2 | -7.538 | 0.025 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 6.029 | 0.513 | 1.5348 / 55.66 | element 2, asphere |
| 5 | -10.935 | 0.278 | air | asphere |
| 6 | -3.418 | 0.22 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 16.109 | 0.115 | air | asphere |
| 8 | 3.871 | 0.485 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -10.847 | 0.396 | air | asphere |
| 10 | -2.31 | 0.509 | 1.6142 / 25.58 | element 5, asphere |
| 11 | -1.093 | 0.03 | air | asphere |
| 12 | 10.232 | 0.839 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 1.103 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.515E-02 | 5.369E-03 | -9.424E-03 | 7.979E-02 | -4.129E-02 | -2.026E-03 | 0 |
| 2 | 0 | -2.447E-03 | 2.031E-02 | 6.836E-02 | 0 | 0 | 0 | 0 |
| 4 | 0 | 4.193E-02 | 3.248E-02 | -7.829E-03 | 0 | 0 | 0 | 0 |
| 5 | 20.43 | -1.5E-01 | -2.249E-02 | 1.238E-01 | -1.354E-01 | 5.327E-02 | 5.284E-03 | -7.114E-03 |
| 6 | 3.536 | -2.737E-01 | 3.051E-01 | 5.906E-02 | -2.347E-01 | 3.294E-02 | 2.736E-02 | 1.037E-03 |
| 7 | 0 | -2.254E-01 | 2.713E-01 | 3.135E-02 | -2.077E-01 | 1.298E-01 | -5.105E-02 | 1.073E-02 |
| 8 | 0 | -4.894E-02 | -7.72E-02 | 1.597E-01 | -1.771E-01 | 6.607E-02 | 3.202E-02 | -2.24E-02 |
| 9 | -91.89 | 9.285E-03 | -6.617E-03 | -2.617E-02 | 5.633E-05 | -4.387E-03 | 5.02E-03 | -1.607E-03 |
| 10 | 1.692 | 5.375E-02 | -7.348E-02 | 2.851E-02 | -3.155E-03 | -6.132E-03 | 4.392E-03 | -3.282E-03 |
| 11 | -0.4947 | 1.456E-01 | -1.449E-01 | 1.141E-01 | -5.496E-02 | 1.502E-02 | -5.338E-04 | 4.992E-04 |
| 12 | 15.58 | -2.032E-01 | 4.289E-02 | -7.925E-03 | 1.116E-02 | -5.48E-03 | 1.049E-04 | 2.505E-04 |
| 13 | -5.34 | -8.327E-02 | 3.605E-02 | -1.285E-02 | 3.19E-03 | -5.268E-04 | 4.953E-05 | -1.999E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.407 | mm | 0.0136 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.1 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
