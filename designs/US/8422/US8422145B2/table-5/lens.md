# Miniature camera lens, 5 elements, 5.7 mm, f/2.8

- lens: US8422145B2/table-5
- source: US8422145B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 5 elements and 9 aspheric surfaces. The focal length is 5.7 mm at
f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.974 | 0.72 | 1.5311 / 56.00 | element 1, conic |
| 2 | -14.375 | 0.15 | air | asphere |
| 3 | -4.100 | 0.35 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 55.800 | 0.36 | air | asphere |
| 5 | 5.600 | 0.34 | 1.5311 / 56.00 | element 3, asphere |
| 6 | 3.868 | 0.75 | air | asphere |
| 7 | -3.010 | 0.82 | 1.5311 / 56.00 | element 4, asphere |
| 8 | -1.634 | 0.27 | air | asphere |
| 9 | 4.156 | 0.88 | 1.5311 / 56.00 | element 5, asphere |
| 10 | 1.582 | 0.83 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.20 | filter or cover glass |
| 12 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.26 | -6.011E-03 | 4.555E-03 | -1.14E-02 | 5.896E-03 | -7.66E-03 | 5.633E-03 | -3.706E-03 |
| 2 | 0 | 3.346E-02 | -2.148E-02 | -1.342E-02 | -1.061E-02 | 3.525E-03 | 0 | 0 |
| 3 | 1.248 | 1.407E-01 | -1.057E-01 | 4.976E-02 | -1.79E-02 | -1.431E-02 | 1.182E-02 | 0 |
| 4 | 0 | 1E-01 | -4.704E-02 | 1.326E-02 | 1.542E-02 | -1.468E-02 | 5.766E-03 | 0 |
| 5 | -20.645 | -5.387E-02 | -6.34E-03 | -1.971E-03 | 2.628E-03 | 0 | 0 | 0 |
| 6 | 1.356 | -4.023E-02 | 2.476E-04 | 1.005E-03 | 6.17E-04 | 0 | 0 | 0 |
| 7 | -0.508 | 5.679E-02 | -4.556E-02 | 2.594E-02 | -7.443E-03 | 8.944E-04 | 0 | 0 |
| 8 | -0.656 | 3.073E-02 | -5.791E-03 | -8.59E-04 | 1.367E-03 | -1.517E-04 | 0 | 0 |
| 9 | -29.637 | -6.996E-02 | 1.53E-02 | -1.966E-03 | 5.619E-05 | 2.207E-05 | -1.613E-06 | -4.417E-08 |
| 10 | -5.617 | -4.594E-02 | 1.064E-02 | -2.039E-03 | 2.506E-04 | -2.003E-05 | 9.526E-07 | -2.202E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.0228 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
