# Miniature camera lens, 6 elements, 5.57 mm, f/3

- lens: US9341822B2/example-3
- source: US9341822B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 3
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.57 mm at f/3, with a half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.411 | 0.31 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.411 | 0.12 | air | stop, asphere |
| 3 | 2.584 | 0.786 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -3.786 | 0.03 | air | asphere |
| 5 | 13.454 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 2.712 | 0.651 | air | asphere |
| 7 | -2.286 | 0.619 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.734 | 0.066 | air | asphere |
| 9 | 2.736 | 0.534 | 1.6142 / 26 | element 5, asphere |
| 10 | 2.425 | 0.377 | air | asphere |
| 11 | -2.777 | 0.49 | 1.5346 / 56.1 | element 6, asphere |
| 12 | -10.661 | 0.04 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 1.829 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.574E-02 | -2.408E-03 | -6.584E-02 | 4.778E-02 | -1.745E-04 | -1.483E-02 | 4.339E-03 |
| 2 | 0 | -8.011E-02 | -9.318E-02 | -1.939E-02 | 2.819E-02 | 5.15E-02 | -5.701E-02 | 1.391E-02 |
| 3 | 0 | 3.737E-02 | -5.662E-02 | 9.497E-04 | 6.629E-03 | 1.907E-02 | -1.547E-02 | -2.843E-03 |
| 4 | 0 | 3.028E-02 | -4.81E-03 | 1.48E-03 | -1.931E-02 | 4.487E-03 | -1.826E-05 | -4.979E-04 |
| 5 | 0 | -1.489E-01 | 2.903E-02 | 8.808E-04 | 2.428E-03 | 1.435E-02 | -9.417E-03 | 2.33E-03 |
| 6 | 0 | -1.486E-01 | 3.921E-02 | -3.126E-03 | 3.864E-05 | -4.673E-03 | 8.094E-03 | -2.132E-03 |
| 7 | 0 | 1.493E-01 | -9.462E-02 | 6.796E-02 | -7.982E-02 | 5.416E-02 | -2.336E-02 | 3.969E-03 |
| 8 | 0 | 7.146E-02 | 2.321E-02 | -3.123E-03 | 2.538E-03 | -5.186E-03 | 1.796E-03 | 2.765E-05 |
| 9 | 0 | -1.612E-01 | 2.896E-02 | 2.664E-03 | -7.024E-03 | 1.339E-03 | 1.967E-04 | -6.638E-05 |
| 10 | 0 | -1.729E-01 | 4.397E-02 | -1.147E-02 | 1.109E-03 | 2.599E-04 | -6.764E-05 | 2.959E-06 |
| 11 | 0 | -1.458E-02 | 1.675E-02 | -3.26E-03 | 5.684E-04 | -7.722E-05 | 2.945E-06 | 4.082E-07 |
| 12 | 0 | -2.949E-02 | 2.146E-02 | -5.72E-03 | 5.604E-04 | 1.266E-05 | -5.799E-06 | 2.795E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
