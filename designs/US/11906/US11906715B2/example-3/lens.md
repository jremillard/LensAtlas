# Camera lens, 13 elements, 30.913 mm, f/3.57

- lens: US11906715B2/example-3
- source: US11906715B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.913
- f_number: 3.57
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 30.913 mm at f/3.57, with a half field of
43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.31292 | 2 | 1.81 / 41 | element 1, asphere |
| 2 | 17.38594 | 7.97 | air | asphere |
| 3 | -61.02975 | 1.05 | 1.497 / 81.59 | element 2 |
| 4 | 55.99901 | 2.444 | air |  |
| 5 | -175.23762 | 2.994 | 1.71736 / 29.51 | element 3 |
| 6 | -64.67485 | 7.677 | air |  |
| 7 | 47.96286 | 5.233 | 1.72 / 43.69 | element 4 |
| 8 | -71.42953 | 6.126 | air |  |
| 9 | 24.00874 | 1 | 1.80166 / 44.28 | element 5 |
| 10 | 14.00153 | 6.713 | 1.60042 / 61.94 | element 6 |
| 11 | 156.45803 | 6.513 | air |  |
| 12 | infinity | 4.988 | air | stop |
| 13 | 48.14207 | 1.5 | 1.91082 / 35.25 | element 7 |
| 14 | 10.5912 | 5.79 | 1.56907 / 71.31 | element 8 |
| 15 | 346.00707 | 4.853 | air |  |
| 16 | -84.02309 | 5 | 1.58913 / 61.15 | element 9, asphere |
| 17 | -18.00757 | 1.232 | air | asphere |
| 18 | -356.46683 | 5.407 | 2.00272 / 19.32 | element 10 |
| 19 | -30.01424 | 1.026 | 1.738 / 32.33 | element 11 |
| 20 | 48.39223 | 3.672 | air |  |
| 21 | -48.10262 | 0.9 | 1.98613 / 16.48 | element 12 |
| 22 | -122.10592 | 3.02 | air |  |
| 23 | 137.7953 | 3.842 | 1.63545 / 59.73 | element 13 |
| 24 | -115.98254 | 24.391 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.7190323E-06 | -7.4474335E-07 | 3.0051321E-08 | 8.1417469E-12 | 2.641944E-11 | -8.4613032E-13 | -6.7674963E-14 |
| 2 | 0 | -1.0324755E-05 | -9.9518618E-07 | -6.4950083E-09 | 1.0528595E-09 | -1.9802457E-10 | 9.3801528E-12 | -2.6840622E-14 |
| 16 | 0 | -3.6874743E-05 | 1.5262016E-06 | 2.2784479E-07 | -9.82093E-08 | 4.286643E-10 | 1.4337539E-09 | 4.1053517E-11 |
| 17 | 0 | -1.7507432E-05 | 1.8963888E-06 | -1.6630172E-07 | -4.0718008E-08 | 3.0729611E-09 | 2.2019263E-10 | -1.0135846E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | -5.2825214E-15 | 1.3685955E-17 | -2.181723E-17 | 1.9880799E-18 | 7.8661839E-20 | 9.0261546E-21 | -5.4358767E-22 |
| 2 | -9.6141003E-14 | 9.2320265E-15 | -9.7218804E-16 | 3.3672325E-17 | 4.2370872E-18 | -9.1536371E-19 | 7.0329374E-20 |
| 16 | -1.4808362E-11 | -7.4799199E-13 | 9.9226988E-14 | 2.1856025E-15 | 2.2178857E-16 | -2.2420853E-16 | 3.2929455E-17 |
| 17 | -1.3635971E-12 | 3.6925212E-14 | -2.684712E-14 | 1.3212027E-15 | 1.8274698E-16 | 3.5944816E-17 | -3.1433068E-18 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | -4.4806487E-23 | 2.0403062E-24 | -5.5439226E-27 |
| 2 | -3.5736344E-22 | -1.5453784E-22 | 3.7714093E-24 |
| 16 | 2.2161945E-19 | -2.7567893E-19 | 1.1764954E-20 |
| 17 | -6.075351E-19 | 6.085481E-20 | -9.4474266E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.913 | mm | 0.124 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
