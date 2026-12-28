# Miniature camera lens, 6 elements, 6.3 mm, f/2.4

- lens: US9835825B2/example-4
- source: US9835825B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.4
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 6.3 mm at f/2.4, with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.949 | 0.909 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | -98.128 | 0.055 | air | asphere |
| 3 | -229.614 | 0.237 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 4.566 | 0.559 | air | asphere |
| 5 | 20.772 | 0.98 | 1.5346 / 56.1 | element 3, asphere |
| 6 | -13.495 | 0.177 | air | asphere |
| 7 | -11.944 | 0.238 | 1.5346 / 56.1 | element 4, asphere |
| 8 | 52.527 | 0.526 | air | asphere |
| 9 | 4.754 | 0.696 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 4.174 | 0.341 | air | asphere |
| 11 | -15.27 | 0.945 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.792 | 0.15 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.582 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.252E-03 | 1.015E-02 | -1.581E-02 | 6.976E-03 | 3.286E-03 | -3.094E-03 | 5.528E-04 |
| 2 | 0 | 1.743E-01 | -4.56E-01 | 5.706E-01 | -3.726E-01 | 1.243E-01 | -2.026E-02 | 1.581E-03 |
| 3 | 0 | 1.881E-01 | -4.965E-01 | 6.069E-01 | -3.275E-01 | 3.112E-02 | 3.293E-02 | -8.402E-03 |
| 4 | 0 | 7.13E-02 | -1.381E-01 | 1.9E-01 | -8.825E-02 | -1.555E-02 | 2.213E-02 | -3.252E-03 |
| 5 | 0 | 4.354E-04 | -2.128E-02 | 4.538E-02 | -5.976E-02 | 4.648E-02 | -2.058E-02 | 3.465E-03 |
| 6 | 0 | -1.697E-02 | -1.468E-03 | -2.963E-02 | 1.397E-02 | -1.849E-03 | -9.515E-04 | 3.661E-04 |
| 7 | 0 | -5.057E-02 | 2.576E-02 | -3.928E-02 | 2.619E-03 | 9.02E-04 | 3.078E-03 | -8.405E-04 |
| 8 | 0 | -1.028E-01 | 1.035E-01 | -7.558E-02 | 2.323E-02 | 2.053E-03 | -2.476E-03 | 3.699E-04 |
| 9 | 0 | -1.21E-01 | 4.499E-02 | -2.28E-02 | 3.768E-03 | 2.025E-03 | -1.144E-03 | 1.578E-04 |
| 10 | 0 | -7.454E-02 | 4.11E-03 | 3.789E-04 | -5.602E-05 | 1.397E-05 | 1.279E-06 | -3.94E-07 |
| 11 | 0 | -8.124E-02 | 1.551E-02 | -1.272E-04 | -1.421E-04 | 6.317E-07 | 9.076E-07 | -1.017E-08 |
| 12 | 0 | -9.633E-02 | 2.184E-02 | -2.375E-03 | 7.748E-05 | 2.621E-06 | 1.777E-08 | -1.673E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
