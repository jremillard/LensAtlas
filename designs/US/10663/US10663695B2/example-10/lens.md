# Miniature camera lens, 6 elements, 3.44 mm, f/2

- lens: US10663695B2/example-10
- source: US10663695B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.44 mm at f/2, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3307 | air | stop |
| 2 | 1.1656 | 0.5915 | 1.535 / 55.66 | element 1, asphere |
| 3 | 3.2584 | 0.02 | air | asphere |
| 4 | 4.2192 | 0.22 | 1.65 / 21.54 | element 2, asphere |
| 5 | 2.8917 | 0.3502 | air | asphere |
| 6 | 64.3687 | 0.3323 | 1.535 / 55.66 | element 3, asphere |
| 7 | -28.0162 | 0.304 | air | asphere |
| 8 | -1.9365 | 0.3653 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.8541 | 0.02 | air | asphere |
| 10 | -3.6746 | 0.3331 | 1.65 / 21.54 | element 5, asphere |
| 11 | -5.2942 | 0.0884 | air | asphere |
| 12 | -9.0064 | 0.3454 | 1.535 / 55.66 | element 6, asphere |
| 13 | 1.3243 | 0.1508 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6084 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.022505E-02 | 2.356933E-02 | 7.281789E-02 | -5.384696E-01 | 9.67558E-01 | -7.247154E-01 | 0 |
| 3 | 0 | -6.870573E-01 | 1.318411E+00 | -9.087701E-02 | -3.800909E+00 | 5.361136E+00 | -2.420149E+00 | 0 |
| 4 | 0 | -6.21736E-01 | 1.527953E+00 | -4.406743E-01 | -3.538117E+00 | 5.811253E+00 | -2.7225E+00 | 0 |
| 5 | 0 | -3.810617E-02 | 7.970939E-01 | -1.79688E+00 | 4.732877E+00 | -7.977381E+00 | 7.291796E+00 | 0 |
| 6 | 0 | -2.275473E-01 | 3.697978E-01 | -3.341046E+00 | 1.086985E+01 | -1.758402E+01 | 1.138492E+01 | 0 |
| 7 | 0 | -1.438132E-01 | 9.149466E-03 | -1.003509E+00 | 2.470956E+00 | -3.197994E+00 | 2.003472E+00 | -2.874541E-01 |
| 8 | 0 | 3.092851E-02 | 6.03846E-02 | -2.825179E-01 | 1.40084E-01 | 1.082234E-01 | -8.986417E-02 | 1.744251E-02 |
| 9 | -3 | 7.469268E-02 | -3.792828E-01 | 8.990079E-01 | -8.283808E-01 | 3.38628E-01 | -4.906978E-02 | -1.458128E-03 |
| 10 | 0 | 1.631644E-01 | -5.773575E-01 | 1.027874E+00 | -1.018327E+00 | 5.132409E-01 | -1.195106E-01 | 9.53928E-03 |
| 11 | 0 | -1.689672E-02 | -1.522919E-01 | 3.456524E-01 | -3.338282E-01 | 1.569316E-01 | -3.54782E-02 | 3.10387E-03 |
| 12 | 0 | -3.053348E-01 | 2.629008E-01 | -1.1542E-01 | 3.276455E-02 | -6.087204E-03 | 6.702436E-04 | -3.273933E-05 |
| 13 | -11 | -1.838253E-01 | 1.539175E-01 | -1.006508E-01 | 4.158624E-02 | -1.012698E-02 | 1.308355E-03 | -6.843487E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
