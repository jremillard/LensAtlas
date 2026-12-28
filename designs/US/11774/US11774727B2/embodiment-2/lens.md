# Miniature camera lens, 8 elements, 6.764 mm, f/2.8

- lens: US11774727B2/embodiment-2
- source: US11774727B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.764
- f_number: 2.8
- half_field_deg: 26.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 6.764 mm at f/2.8, with a half field of
26.45 degrees.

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
- Half field: 26.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.007 | air | stop in the patent, stop |
| 2 | 1.656 | 0.736 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 36.409 | 0.03 | air | 2 in the patent, asphere |
| 4 | 10.448 | 0.23 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 22.692 | 0.076 | air | 4 in the patent, asphere |
| 6 | -8.391 | 0.23 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 4.764 | 0.12 | air | 6 in the patent, asphere |
| 8 | 8.382 | 0.23 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -7.575 | 0.03 | air | 8 in the patent, asphere |
| 10 | -4.192 | 0.246 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | 7.648 | 0.084 | air | 10 in the patent, asphere |
| 12 | 8.604 | 1.154 | 1.67 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | 10.324 | 0.13 | air | 12 in the patent, asphere |
| 14 | -23.147 | 0.468 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 9.606 | 0.394 | air | 14 in the patent, asphere |
| 16 | 12.472 | 1.8 | 1.5844 / 28.22 | 15 in the patent, element 8, asphere |
| 17 | 14.352 | 0.201 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.713 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36434 | 1.1524E-02 | -3.1951E-04 | 2.0009E-02 | -7.3074E-02 | 1.5951E-01 | -2.1746E-01 | 1.7885E-01 |
| 3 | -74.937 | -7.2624E-02 | 2.4975E-01 | -3.5062E-01 | -1.787E-01 | 1.3873E+00 | -2.1561E+00 | 1.675E+00 |
| 4 | 37.233 | -7.4038E-02 | 2.4661E-01 | -2.2148E-01 | -4.7822E-01 | 1.5813E+00 | -1.8159E+00 | 9.4831E-01 |
| 5 | -99 | 3.0842E-03 | -1.7703E-01 | 1.1817E+00 | -3.3584E+00 | 5.2197E+00 | -4.4353E+00 | 1.7523E+00 |
| 6 | -38.842 | 5.5262E-02 | -6.5385E-01 | 3.1097E+00 | -8.8066E+00 | 1.6077E+01 | -1.9021E+01 | 1.4278E+01 |
| 7 | -55.094 | 1.3538E-01 | -8.1373E-01 | 3.2774E+00 | -9.9641E+00 | 2.0857E+01 | -2.8975E+01 | 2.5213E+01 |
| 8 | -99 | -2.4502E-02 | -3.9038E-01 | 2.1303E+00 | -8.4965E+00 | 2.1439E+01 | -3.3752E+01 | 3.108E+01 |
| 9 | 53.916 | -1.8047E-01 | 7.805E-01 | 4.1962E-01 | -1.7732E+01 | 7.3707E+01 | -1.4926E+02 | 1.6462E+02 |
| 10 | -17.234 | -9.9111E-02 | 8.3309E-01 | -1.5754E+00 | -7.8719E+00 | 4.6873E+01 | -1.0571E+02 | 1.2342E+02 |
| 11 | -2.9653 | -1.0535E-01 | 4.872E-01 | -2.2039E+00 | 5.9273E+00 | -9.5271E+00 | 9.5075E+00 | -5.7514E+00 |
| 12 | 43.867 | -2.232E-01 | 2.853E-01 | -8.1552E-01 | 1.8524E+00 | -2.6351E+00 | 2.453E+00 | -1.4852E+00 |
| 13 | 36.637 | -6.4695E-02 | 6.8403E-02 | -5.3383E-02 | 5.5914E-02 | -4.9193E-02 | 2.7552E-02 | -9.1569E-03 |
| 14 | -38.98 | -6.6562E-02 | 1.381E-01 | -1.3447E-01 | 9.2166E-02 | -4.9354E-02 | 1.9778E-02 | -5.175E-03 |
| 15 | -99 | -5.4331E-02 | 1.0847E-01 | -9.1687E-02 | 4.5325E-02 | -1.4552E-02 | 3.0856E-03 | -4.185E-04 |
| 16 | -13.113 | -5.6607E-02 | 3.985E-02 | -1.7607E-02 | 5.5935E-03 | -1.2953E-03 | 2.1188E-04 | -2.3047E-05 |
| 17 | -2.7835 | -2.5232E-02 | 4.5128E-03 | -5.355E-04 | -1.03E-04 | 6.0743E-05 | -1.284E-05 | 1.4561E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -8.1702E-02 | 1.5992E-02 |
| 3 | -6.7781E-01 | 1.1629E-01 |
| 4 | -1.809E-01 | -5.1714E-03 |
| 5 | -9.5492E-02 | -8.3278E-02 |
| 6 | -6.2303E+00 | 1.2164E+00 |
| 7 | -1.2215E+01 | 2.4801E+00 |
| 8 | -1.4669E+01 | 2.5271E+00 |
| 9 | -9.4138E+01 | 2.1714E+01 |
| 10 | -7.3667E+01 | 1.772E+01 |
| 11 | 1.915E+00 | -2.6759E-01 |
| 12 | 5.2319E-01 | -8.0008E-02 |
| 13 | 1.6379E-03 | -1.2085E-04 |
| 14 | 7.5658E-04 | -4.6326E-05 |
| 15 | 3.2907E-05 | -1.1386E-06 |
| 16 | 1.4693E-06 | -4.0884E-08 |
| 17 | -8.6645E-08 | 2.0851E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.764 | mm | 0.0271 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 26.45 deg | 3.4 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
