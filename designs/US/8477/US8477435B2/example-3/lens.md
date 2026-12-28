# Miniature camera lens, 4 elements, 4.78 mm, f/2.8

- lens: US8477435B2/example-3
- source: US8477435B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.78 mm at f/2.8, with a half field of 31 degrees.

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.411 | 0.861 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -7.24 | 0.05 | air | asphere |
| 4 | 17.416 | 0.3683 | 1.6142 / 26 | element 2, asphere |
| 5 | 1.68 | 0.35 | air | asphere |
| 6 | -3.308 | 0.5945 | 1.5247 / 56.2 | element 3, asphere |
| 7 | -3.364 | 0.1068 | air | asphere |
| 8 | 234.698 | 1.3743 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -50.369 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 1.0069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.7124973 | -3.340274E-02 | -3.029348E-02 | 6.979722E-02 | -9.045849E-02 | 0 | 0 | 0 |
| 3 | 69.83134 | 2.332465E-03 | 3.712007E-01 | -3.32791E-01 | -7.740465E-02 | 0 | 0 | 0 |
| 4 | 0 | -8.121136E-02 | 2.083994E-01 | 1.57126E-01 | -6.573071E-01 | 0 | 0 | 0 |
| 5 | -0.9757836 | -6.636112E-02 | 3.116588E-01 | -1.762056E-01 | -3.366125E-02 | 0 | 0 | 0 |
| 6 | 0 | -8.748924E-03 | 1.037168E-01 | -3.758805E-03 | -2.285585E-02 | -4.064712E-02 | -2.194039E-02 | 2.286998E-02 |
| 7 | -2.737729 | 4.928961E-02 | 3.065535E-02 | -4.016071E-03 | -4.828806E-03 | -1.72635E-03 | -1.815072E-04 | 2.997076E-04 |
| 8 | 0 | -2.008279E-02 | 4.399177E-03 | -2.38779E-03 | 6.590908E-04 | 5.220571E-04 | 5.283383E-05 | -1.068386E-04 |
| 9 | -1000 | -1.844311E-02 | -1.172968E-02 | 3.852888E-03 | -5.876908E-04 | -5.598068E-05 | 1.371329E-05 | -4.07082E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
