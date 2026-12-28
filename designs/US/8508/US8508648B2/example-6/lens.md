# Miniature camera lens, 4 elements, 3.624 mm, f/2.16

- lens: US8508648B2/example-6
- source: US8508648B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.624
- f_number: 2.16
- half_field_deg: 39.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.624 mm at f/2.16, with a half field of 39.48 degrees.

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
- Half field: 39.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.088 | 0.77 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 24.735 | 0.115 | air | asphere |
| 4 | 7.492 | 0.28 | 1.6142 / 26 | element 2, asphere |
| 5 | 3.35 | 0.65 | air | asphere |
| 6 | -1.195 | 0.36 | 1.5434 / 56 | element 3, asphere |
| 7 | -1.031 | 0.25 | air | asphere |
| 8 | 1.124 | 0.56 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 0.942 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 11 | infinity | 1.0217 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.5268068 | 1.962662E-02 | -1.203564E-01 | 2.038267E-01 | -1.63468E-01 | 0 | 0 | 0 |
| 3 | 0 | -7.715397E-02 | -4.575447E-01 | 5.105667E-01 | -2.44658E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.298323E-01 | -8.194405E-01 | 8.256134E-01 | -2.583833E-01 | 0 | 0 | 0 |
| 5 | 7.347353 | -5.543249E-03 | -5.892791E-01 | 8.334172E-01 | -6.20692E-01 | 1.716501E-01 | 0 | 0 |
| 6 | -1.831302 | 9.883826E-02 | -9.617348E-02 | -9.233483E-03 | 4.983944E-02 | 1.43388E-01 | -2.41332E-01 | 9.355704E-02 |
| 7 | -0.4775867 | -2.335358E-01 | 8.144476E-01 | -1.12471E+00 | 8.024938E-01 | -1.16454E-01 | -9.578033E-02 | 3.04256E-02 |
| 8 | -10.07348 | -1.283652E-01 | 9.197427E-02 | -5.632697E-02 | 2.170959E-02 | -4.677104E-03 | 4.145128E-04 | 0 |
| 9 | -5.418946 | -1.303724E-01 | 7.997797E-02 | -4.336188E-02 | 1.546675E-02 | -3.526559E-03 | 4.627133E-04 | -2.743192E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.624 | mm | 0.0145 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
