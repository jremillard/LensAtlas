# Miniature camera lens, 5 elements, 2.89 mm, f/2.4

- lens: US9678306B2/example-6
- source: US9678306B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.4
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 2.89 mm at f/2.4, with a
half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.082 | air | stop |
| 2 | 1.65 | 0.327 | 1.544 / 55.57 | element 1, asphere |
| 3 | 2.07 | 0.056 | air | asphere |
| 4 | 1.541 | 0.362 | 1.544 / 55.57 | element 2, asphere |
| 5 | 100 | 0.06 | air | asphere |
| 6 | -4.236 | 0.238 | 1.614 / 25.58 | element 3, asphere |
| 7 | 8.533 | 0.256 | air | asphere |
| 8 | infinity | 0.247 | 1.544 / 55.57 | asphere |
| 9 | infinity | 0.16 | air | asphere |
| 10 | -21.346 | 0.438 | 1.544 / 55.57 | element 4, asphere |
| 11 | -0.844 | 0.109 | air | asphere |
| 12 | -135.9967 | 0.416 | 1.535 / 56.16 | element 5, asphere |
| 13 | 0.7786 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -13.29 | 2.958E-01 | -9.136E-01 | 1.64E+00 | -2.593E+00 | 9.089E-01 | -1.764E-01 |
| 3 | 0 | -4.099E-01 | -5.44E-01 | -7.154E-01 | 4.192E+00 | -8.083E+00 | 6.222E+00 |
| 4 | 0 | -2.689E-01 | -5.814E-01 | 1.263E+00 | -9.464E+00 | 2.101E+01 | -1.542E+01 |
| 5 | 0 | -2.069E-01 | 4.326E-02 | 4.9E-01 | -4.335E+00 | 6.476E+00 | -3.175E+00 |
| 6 | 5.538 | -3.478E-01 | 1.757E-01 | 2.111E+00 | -4.793E+00 | 3.34E+00 | 0 |
| 7 | 100 | -9.472E-02 | 1.466E-02 | 5.382E-01 | -8.175E-01 | 4.048E-01 | 0 |
| 8 | 0 | -1.473E-01 | 1.786E-01 | -1.017E+00 | 2.452E+00 | -2.755E+00 | 1.2E+00 |
| 9 | 0 | -3.547E-01 | 1.221E-01 | 2.372E-02 | 8.709E-02 | 0 | 0 |
| 10 | 0 | -1.391E-01 | -4.513E-02 | 1.039E-01 | -2.864E-02 | 0 | 0 |
| 11 | -5.837 | -1.552E-01 | 4.855E-01 | -7.654E-01 | 6.182E-01 | -2.207E-01 | 2.447E-02 |
| 12 | 0 | -1.811E-01 | -1.755E-02 | 4.982E-02 | -3.238E-03 | -6.735E-04 | -1.023E-03 |
| 13 | -5.776 | -1.711E-01 | 1.014E-01 | -4.802E-02 | 1.455E-02 | -2.532E-03 | 1.828E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.4 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
