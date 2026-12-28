# Miniature camera lens, 5 elements, 4.15 mm, f/2.2

- lens: US9798116B2/example-3
- source: US9798116B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 4.15 mm at f/2.2, with a
half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.276 | air | stop |
| 2 | 1.718 | 0.507 | 1.544 / 55.57 | element 1, asphere |
| 3 | 9.438 | 0.133 | air | asphere |
| 4 | 2.996 | 0.22 | 1.639 / 23.23 | element 2, asphere |
| 5 | 1.801 | 0.415 | air | asphere |
| 6 | -13.134 | 0.372 | 1.544 / 55.57 | element 3, asphere |
| 7 | -2.511 | 0.02 | air | asphere |
| 8 | infinity | 0.259 | 1.535 / 55.66 | asphere |
| 9 | infinity | 0.39 | air | asphere |
| 10 | -0.847 | 0.364 | 1.639 / 23.23 | element 4, asphere |
| 11 | -1.23 | 0.024 | air | asphere |
| 12 | 2.022 | 1.236 | 1.544 / 55.57 | element 5, asphere |
| 13 | 1.955 | 0.54 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.16E-03 | 3.761E-02 | -5.439E-02 | -6.624E-03 | 9.68E-02 | -7.115E-02 | 0 |
| 3 | 15.32 | -7.454E-02 | 1.085E-01 | -8.601E-02 | -1.322E-02 | 4.563E-02 | -3.629E-02 | 0 |
| 4 | -31.12 | -1.356E-01 | 1.092E-01 | 1.417E-02 | -1.441E-01 | 4.376E-02 | 2.283E-02 | 0 |
| 5 | -10.38 | -1.86E-02 | 1.024E-02 | 1.288E-01 | -2.425E-01 | 1.564E-01 | -2.795E-02 | 0 |
| 6 | 0 | -8.171E-02 | -4.947E-02 | 3.894E-02 | -3.019E-03 | 2.399E-02 | 5.154E-02 | -4.171E-02 |
| 7 | 3.428 | -2.431E-02 | -5.037E-02 | 2.458E-02 | 4.834E-02 | 4.622E-03 | 6.046E-03 | 0 |
| 8 | 0 | -3.669E-02 | -2.386E-02 | 7.154E-03 | 0 | 0 | 0 | 0 |
| 9 | 0 | -3.058E-02 | 5.094E-04 | -2.151E-04 | 0 | 0 | 0 | 0 |
| 10 | -4.363 | -7.187E-02 | -1.232E-02 | 1.202E-01 | -4.675E-02 | -7.169E-03 | 3.261E-03 | 4.275E-04 |
| 11 | -0.7103 | 1.087E-01 | -3.615E-02 | 2.303E-02 | 9.586E-03 | -3.12E-03 | -2.651E-03 | 7.816E-04 |
| 12 | -21.41 | -1.162E-01 | 6.629E-02 | -4.189E-02 | 2.108E-02 | -5.88E-03 | 8.242E-04 | -4.621E-05 |
| 13 | -8.826 | -4.764E-02 | 1.807E-02 | -7.454E-03 | 2.165E-03 | -3.877E-04 | 3.801E-05 | -1.548E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.24 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.0 deg | 3.06 | mm | 0.0612 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
