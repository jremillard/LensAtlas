# Miniature camera lens, 6 elements, 4.83 mm, f/2.1

- lens: US10330893B2/example-6
- source: US10330893B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.83
- f_number: 2.1
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.83 mm at f/2.1, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.942 | 0.827 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 24.93 | 0.031 | air | asphere |
| 3 | -97.261 | 0.237 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 3.323 | 0.183 | air | asphere |
| 5 | 2.804 | 0.488 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 13.741 | 0.419 | air | asphere |
| 7 | -2.739 | 0.449 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -3.05 | 0.327 | air | asphere |
| 9 | 3.703 | 0.975 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 3.148 | 0.318 | air | asphere |
| 11 | 8.798 | 0.617 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.35 | 0.15 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.593 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.785E-03 | 1.314E-02 | -2.182E-02 | 7.155E-03 | 3.957E-03 | -3.531E-03 | 2.974E-05 |
| 2 | 0 | 1.698E-01 | -5.006E-01 | 5.799E-01 | -3.652E-01 | 1.017E-01 | 1.781E-03 | -5.235E-03 |
| 3 | 0 | 1.64E-01 | -4.852E-01 | 6.09E-01 | -3.537E-01 | 5.157E-02 | 3.53E-02 | -1.201E-02 |
| 4 | 0 | 1.296E-03 | -9.417E-02 | 1.695E-01 | -8.623E-02 | -8.25E-03 | 2.093E-02 | -4.618E-03 |
| 5 | 0 | -3.064E-02 | -6.295E-02 | 6.893E-02 | -7.79E-02 | 4.864E-02 | -1.52E-02 | 3.231E-03 |
| 6 | 0 | 8.027E-03 | -1.072E-02 | -3.107E-02 | 1.538E-02 | -1.135E-03 | -1.92E-04 | 8.638E-04 |
| 7 | 0 | -2.903E-02 | 4.064E-02 | -2.03E-02 | 1.767E-03 | 1.253E-03 | 2.597E-03 | -1.248E-03 |
| 8 | 0 | -1.262E-01 | 1.138E-01 | -6.269E-02 | 2.26E-02 | 2.547E-04 | -2.424E-03 | 3.628E-04 |
| 9 | 0 | -1.578E-01 | 6.936E-02 | -3.62E-02 | 1.02E-02 | 6.744E-04 | -1.511E-03 | 2.836E-04 |
| 10 | 0 | -6.6E-02 | 4.586E-03 | 1.456E-04 | -1.41E-04 | 2.003E-05 | 4.075E-07 | -1.474E-07 |
| 11 | 0 | -8.132E-02 | 1.361E-02 | -1.045E-04 | -1.114E-04 | 2.563E-07 | 8.275E-07 | -2.883E-08 |
| 12 | 0 | -8.36E-02 | 1.569E-02 | -1.399E-03 | 9.769E-06 | 4.721E-06 | -1.804E-08 | -1.632E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
