# Miniature camera lens, 6 elements, 4.42 mm, f/2.2

- lens: US9448387B2/example-6
- source: US9448387B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 2.2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.42 mm at f/2.2, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.438 | 0.525 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -5 | 0.105 | air | stop, asphere |
| 3 | -6.491 | 0.716 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -2.18 | 0.071 | air | asphere |
| 5 | -10.432 | 0.279 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.495 | 0.518 | air | asphere |
| 7 | -2.26 | 0.6 | 1.6142 / 26 | element 4, asphere |
| 8 | -2.082 | 0.091 | air | asphere |
| 9 | 3.027 | 1.182 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.475 | 0.323 | air | asphere |
| 11 | 9.088 | 0.358 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.835 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.731 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.124E-02 | -6.397E-03 | -4.038E-02 | 2.15E-02 | 8.504E-03 | -1.982E-02 | 8.8E-03 |
| 2 | 0 | -2.862E-02 | 1.387E-03 | -2.868E-02 | 8.664E-03 | 4.09E-02 | -5.307E-02 | 2.202E-02 |
| 3 | 0 | 3.252E-02 | -1.802E-02 | 2.463E-02 | -5.006E-02 | 3.297E-02 | -1.385E-02 | 4.26E-03 |
| 4 | 0 | -1.717E-02 | -1.864E-02 | 3.377E-04 | 4.36E-04 | -4.128E-04 | 1.749E-03 | -9.217E-04 |
| 5 | 0 | -1.669E-01 | 3.449E-02 | 1.711E-02 | 1.272E-03 | 1.558E-02 | -1.45E-02 | 3.06E-03 |
| 6 | 0 | -1.013E-01 | 3.107E-02 | -2.091E-03 | 2.399E-03 | -7.179E-03 | 6.162E-03 | -1.932E-03 |
| 7 | 0 | 1.764E-01 | -1.312E-01 | 9.052E-02 | -5.515E-02 | 6.803E-03 | 6.051E-03 | -1.996E-03 |
| 8 | 0 | 1.544E-02 | 2.808E-02 | -1.245E-02 | 5.63E-04 | -1.402E-03 | 3.276E-04 | 2.191E-04 |
| 9 | 0 | -1.589E-01 | 6.782E-02 | -2.826E-02 | 5.799E-03 | -1.55E-03 | 3.395E-04 | 2.769E-06 |
| 10 | 0 | -1.297E-01 | 2.914E-02 | -8.582E-03 | 9.292E-04 | 1.999E-04 | -5.198E-05 | 2.927E-06 |
| 11 | 0 | -1.069E-01 | 1.578E-02 | 4.037E-04 | 1.271E-05 | -5.888E-05 | 6.394E-06 | -1.28E-07 |
| 12 | 0 | -8.19E-02 | 2.405E-02 | -3.662E-03 | 2.028E-04 | 9.91E-06 | -1.747E-06 | 6.099E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
