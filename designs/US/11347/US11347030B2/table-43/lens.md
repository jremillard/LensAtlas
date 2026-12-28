# Miniature camera lens, 7 elements, 4.431 mm, f/1.85

- lens: US11347030B2/table-43
- source: US11347030B2
- example: Table 43, TABLE-US-00043 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.431
- f_number: 1.85
- half_field_deg: 39.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple Inc. from the patent "Imaging lens system". It has 7 elements and
14 aspheric surfaces. The focal length is 4.431 mm at f/1.85, with a half field of 39.85 degrees.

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
- Half field: 39.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | infinity | -0.094 | air | 1 in the patent |
| 3 | 3.205 | 0.466 | 1.678 / 55.3 | 2 in the patent, element 1, asphere |
| 4 | 19.147 | 0.05 | air | 3 in the patent, asphere |
| 5 | 29.478 | 0.603 | 1.545 / 56 | 4 in the patent, element 2, asphere |
| 6 | -15.167 | 0.064 | air | 5 in the patent, asphere |
| 7 | 4.972 | 0.27 | 1.671 / 19.5 | 6 in the patent, element 3, asphere |
| 8 | 2.959 | 0.486 | air | 7 in the patent, asphere |
| 9 | 40.884 | 0.486 | 1.545 / 56 | 8 in the patent, element 4, asphere |
| 10 | -7.986 | 0.257 | air | 9 in the patent, asphere |
| 11 | -1.646 | 0.337 | 1.671 / 19.5 | 10 in the patent, element 5, asphere |
| 12 | -2.375 | 0.095 | air | 11 in the patent, asphere |
| 13 | 2.131 | 0.635 | 1.545 / 56 | 12 in the patent, element 6, asphere |
| 14 | 4.027 | 0.383 | air | 13 in the patent, asphere |
| 15 | 2.887 | 0.747 | 1.545 / 56 | 14 in the patent, element 7, asphere |
| 16 | 1.697 | 0.319 | air | 15 in the patent, asphere |
| 17 | infinity | 0.2 | 1.517 / 64.2 | 16 in the patent |
| 18 | infinity | 0.6 | air | 17 in the patent |
| 19 | infinity | -0.002598 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.33453E-02 | 2.21206E-03 | -2.87575E-02 | 1.64859E-02 | -2.75046E-03 | 0 | 0 |
| 4 | 0 | -6.59874E-02 | -6.54625E-04 | 2.59976E-02 | -1.59665E-02 | 3.12712E-03 | 0 | 0 |
| 5 | 0 | -1.39071E-02 | -7.27079E-03 | 7.34537E-02 | -5.23493E-02 | 1.39528E-02 | -1.252E-03 | 0 |
| 6 | 0 | 1.77924E-02 | -1.0558E-02 | -8.42516E-03 | 4.91074E-03 | -1.02281E-03 | 1.94067E-04 | 0 |
| 7 | 0 | -6.51317E-02 | 1.21691E-02 | -1.26592E-02 | 5.00387E-03 | 1.51365E-03 | -5.56235E-04 | 0 |
| 8 | 0 | -7.50044E-02 | 3.71948E-02 | -3.26568E-02 | 2.21537E-02 | -7.80729E-03 | 1.20591E-03 | 0 |
| 9 | 0 | -3.88245E-02 | 3.05634E-03 | -2.36015E-03 | -4.55367E-03 | 1.59262E-03 | 2.33908E-04 | 0 |
| 10 | 0 | -7.80156E-02 | 6.19215E-02 | -6.76501E-02 | 4.93059E-02 | -1.83492E-02 | 2.65054E-03 | 0 |
| 11 | 0 | 4.59427E-02 | 4.3334E-02 | -6.56422E-02 | 7.27541E-02 | -3.72528E-02 | 8.88956E-03 | -8.01808E-04 |
| 12 | 0 | -1.39717E-02 | 4.25585E-03 | 2.10136E-02 | -1.57416E-02 | 6.98548E-03 | -1.80096E-03 | 1.90153E-04 |
| 13 | -1 | -3.91461E-02 | -7.45644E-03 | 4.00291E-03 | -1.53258E-03 | 3.02585E-04 | -2.9427E-05 | 1.24868E-06 |
| 14 | 0 | 4.51843E-02 | -5.12982E-02 | 1.95552E-02 | -4.87089E-03 | 7.40813E-04 | -5.97926E-05 | 1.9311E-06 |
| 15 | -1 | -1.33823E-01 | 3.52857E-02 | -6.17338E-03 | 8.75308E-04 | -8.79522E-05 | 4.94928E-06 | -1.12493E-07 |
| 16 | -1 | -1.44219E-01 | 5.07328E-02 | -1.49682E-02 | 3.19899E-03 | -4.40498E-04 | 3.63818E-05 | -1.63487E-06 |

| surface | A18 |
|---|---|
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |
| 15 | 0 |
| 16 | 3.06948E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.431 | mm | 0.0177 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
