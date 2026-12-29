# Miniature camera lens, 5 elements, 3.9 mm

- lens: US8964309B2/example-11
- source: US8964309B2
- example: Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.8
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.9 mm, with a half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 1.636 | 0.45 | 1.53048 / 55.71 | element 1, asphere |
| 3 | -20 | 0.12 | air | asphere |
| 4 | infinity | 0.3 | 1.63415 / 23.96 | element 2, asphere |
| 5 | 2.511 | 0.29 | air | asphere |
| 6 | 3.101 | 0.45 | 1.53048 / 55.71 | element 3, asphere |
| 7 | 8.333 | 0.54 | air | asphere |
| 8 | -4.84 | 0.5 | 1.53048 / 55.71 | element 4, asphere |
| 9 | -1.325 | 0.57 | air | asphere |
| 10 | -2.439 | 0.35 | 1.53048 / 55.71 | element 5, asphere |
| 11 | 2.147 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.038 | -1.06844E-02 | 4.74155E-02 | -8.82139E-02 | 1.16522E-01 | 0 | 0 |
| 3 | 0 | 8.54837E-03 | 2.04101E-01 | -2.15759E-01 | 1.9202E-01 | 0 | 0 |
| 4 | 0 | -2.99553E-02 | 3.61917E-01 | -3.75964E-01 | 1.24289E-01 | 0 | 0 |
| 5 | -25.864 | 7.73761E-02 | 1.6866E-01 | -2.43279E-01 | 1.57431E-01 | -7.69841E-02 | 0 |
| 6 | -47.15 | -5.76778E-03 | -9.87599E-02 | 1.30998E-01 | 1.00235E-03 | -3.38219E-02 | 0 |
| 7 | -49.474 | -1.07549E-01 | 3.15557E-02 | -6.24924E-02 | 5.68501E-02 | -4.09334E-03 | 0 |
| 8 | 0 | -5.69153E-03 | -4.80032E-02 | 2.67324E-02 | -2.40212E-02 | 1.95764E-03 | 0 |
| 9 | -5.246 | -8.51151E-02 | 7.48039E-02 | -2.46349E-02 | 3.61251E-03 | -2.8934E-04 | 0 |
| 10 | -1.827 | -6.65919E-02 | 2.32721E-02 | 1.78814E-04 | -9.02923E-04 | 6.93806E-05 | 8.04271E-06 |
| 11 | -18.037 | -7.53144E-02 | 2.69268E-02 | -8.86936E-03 | 1.7728E-03 | -2.0399E-04 | 9.36126E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Aperture: the plots of the patent are labelled with this F-number.
