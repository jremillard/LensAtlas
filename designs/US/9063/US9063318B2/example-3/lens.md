# Miniature camera lens, 7 elements, 4.35 mm, f/1.61

- lens: US9063318B2/example-3
- source: US9063318B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 1.61
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 4.35 mm at f/1.61, with a half field of 33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.811 | 0.435 | 1.5346 / 56.16 | element 1, asphere |
| 2 | 2.061 | 0.379 | air | asphere |
| 3 | infinity | -0.31 | air | stop |
| 4 | 2.972 | 0.757 | 1.5346 / 56.16 | element 2, asphere |
| 5 | -4.842 | 0.026 | air | asphere |
| 6 | 2.739 | 0.28 | 1.6355 / 23.911 | element 3, asphere |
| 7 | 1.327 | 0.21 | air | asphere |
| 8 | 10.737 | 0.392 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -6.667 | 0.443 | air | asphere |
| 10 | -2.288 | 0.483 | 1.6355 / 23.911 | element 5, asphere |
| 11 | -2.741 | 0.025 | air | asphere |
| 12 | 2.522 | 0.509 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 6.671 | 0.495 | air | asphere |
| 14 | -4.708 | 0.3 | 1.5438 / 55.57 | element 7, asphere |
| 15 | 4.458 | 0.06 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.198 |  |
| 17 | infinity | 0.611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.541E-02 | -1.294E-02 | 2.519E-03 | -8.191E-03 | 3.676E-03 | -5.541E-04 | -1.56E-05 |
| 2 | 0 | -3.036E-02 | -1.835E-02 | -1.075E-03 | 1.662E-04 | 1.087E-04 | 1.381E-05 | -4.163E-05 |
| 4 | 0 | 1.723E-02 | -7.877E-04 | 6.396E-03 | -1.598E-04 | -1.465E-04 | 5.068E-05 | 1.269E-06 |
| 5 | 0 | 8.057E-02 | -3.527E-02 | 4.455E-03 | 5.365E-03 | -2.077E-03 | 3.349E-04 | 9.495E-11 |
| 6 | -20.79 | -7.974E-02 | 8.318E-04 | 6.39E-03 | 3.628E-04 | 2.432E-04 | -1.814E-10 | -8.206E-11 |
| 7 | -5.518 | -3.273E-03 | -3.079E-02 | 1.859E-02 | 3.98E-03 | -8.549E-03 | 4.813E-03 | 5.236E-12 |
| 8 | 0 | 1.333E-01 | -2.718E-02 | -2.275E-02 | 4.214E-03 | 7.364E-03 | -3.03E-03 | 0 |
| 9 | 0 | 1.166E-01 | 8.934E-03 | -2.356E-02 | 6.432E-03 | 8.451E-05 | -3.635E-04 | 0 |
| 10 | 0 | 1.782E-01 | -1.101E-01 | 3.986E-02 | -4.996E-03 | -1.086E-03 | -7.581E-11 | 6.501E-12 |
| 11 | -2.43 | 2.99E-02 | -2.219E-02 | 1.953E-03 | 3.378E-03 | -6.961E-04 | -2.481E-05 | -4.169E-05 |
| 12 | -10.42 | -1.359E-02 | -3.048E-02 | 4.457E-03 | -2.316E-05 | -8.171E-05 | -2.648E-05 | -1.689E-06 |
| 13 | 0 | 2.248E-02 | -4.633E-02 | 1.394E-02 | -2.365E-03 | 1.547E-04 | -6.468E-07 | 1.539E-07 |
| 14 | 2.886 | -4.729E-02 | 1.124E-02 | 6.397E-04 | -8.194E-05 | -2.782E-05 | -4.383E-08 | 3.462E-07 |
| 15 | -29.41 | -4.789E-02 | 7.971E-03 | -6.186E-04 | 4.033E-05 | -3.314E-07 | -1.067E-06 | 6.428E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
