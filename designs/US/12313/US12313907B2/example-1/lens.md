# Miniature camera lens, 6 elements, 5.89 mm, f/2.4

- lens: US12313907B2/example-1
- source: US12313907B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.89
- f_number: 2.4
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 5.89 mm at f/2.4, with a half field of 26
degrees.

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
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6408 | air | stop |
| 2 | 1.4827 | 0.895 | 1.544 / 55.86 | element 1, asphere |
| 3 | 7.3407 | 0.0899 | air | asphere |
| 4 | 4.7168 | 0.24 | 1.671 / 19.48 | element 2, asphere |
| 5 | 2.2 | 0.3559 | air | asphere |
| 6 | 6.513 | 0.27 | 1.535 / 55.66 | element 3, asphere |
| 7 | 4.4156 | 0.4576 | air | asphere |
| 8 | 5.6189 | 0.243 | 1.671 / 19.48 | element 4, asphere |
| 9 | 6.972 | 1.0239 | air | asphere |
| 10 | -16.0922 | 0.335 | 1.544 / 55.86 | element 5, asphere |
| 11 | 4.2225 | 0.09 | air | asphere |
| 12 | infinity | 0.5797 | 1.671 / 19.48 | element 6, asphere |
| 13 | -13.8009 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3068 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.6384E-04 | 1.886196E-03 | 3.321422E-03 | -3.903985E-03 | 1.868012E-03 | 0 | 0 |
| 3 | 0 | -1.032419E-01 | 2.719422E-01 | -2.697881E-01 | 1.420983E-01 | -3.253013E-02 | 0 | 0 |
| 4 | 0 | -2.778076E-01 | 7.328264E-01 | -9.803038E-01 | 9.240218E-01 | -5.936662E-01 | 2.326502E-01 | -4.245513E-02 |
| 5 | 0 | -2.559684E-01 | 7.25981E-01 | -8.085801E-01 | 5.129072E-02 | 1.971112E+00 | -2.903371E+00 | 1.44255E+00 |
| 6 | 0 | -1.92444E-01 | 8.14048E-02 | 1.144945E+00 | -3.14772E+00 | 4.456886E+00 | -3.37784E+00 | 1.084853E+00 |
| 7 | 0 | -1.893077E-01 | 3.799443E-01 | -2.391491E-01 | 2.811164E-01 | -3.467526E-01 | 1.657299E-01 | 0 |
| 8 | 0 | -2.17267E-01 | 1.979692E-01 | -2.759309E-01 | 4.46939E-01 | -3.896058E-01 | 1.559313E-01 | -2.355769E-02 |
| 9 | 0 | -1.761129E-01 | 1.603319E-01 | -2.171734E-01 | 3.086414E-01 | -2.36499E-01 | 8.61978E-02 | -1.217556E-02 |
| 10 | 0 | -1.376172E-01 | 2.785899E-02 | -6.140662E-03 | 8.13381E-03 | -3.216751E-03 | 5.147373E-04 | -3.043098E-05 |
| 11 | 0 | -1.526294E-01 | 5.920655E-02 | -2.291123E-02 | 6.405009E-03 | -1.047944E-03 | 7.644512E-05 | 0 |
| 12 | 0 | -8.479018E-02 | 6.349554E-02 | -3.511805E-02 | 1.162248E-02 | -2.185163E-03 | 2.237491E-04 | -1.001231E-05 |
| 13 | 0 | -6.942928E-02 | 4.183741E-02 | -1.838274E-02 | 4.970654E-03 | -8.171856E-04 | 8.009891E-05 | -3.638271E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.89 | mm | 0.0236 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 26.0 deg | 2.91 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
