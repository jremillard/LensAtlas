# Wide-angle lens, 5 elements, 1.88 mm, f/2.3

- lens: US10942338B2/example-3
- source: US10942338B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.3
- half_field_deg: 55.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 1.88 mm at f/2.3, with a half field of 55.6 degrees.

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
- Half field: 55.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2481 | 1.535 / 55.66 | element 1, asphere |
| 2 | 4.7974 | 0.4864 | air | asphere |
| 3 | infinity | 0.0756 | air | stop |
| 4 | infinity | 0.6091 | 1.544 / 55.86 | element 2, asphere |
| 5 | -1.1558 | 0.05 | air | asphere |
| 6 | 3.0825 | 0.2439 | 1.661 / 20.37 | element 3, asphere |
| 7 | 1.8028 | 0.2962 | air | asphere |
| 8 | -2.7778 | 0.8339 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.6164 | 0.0835 | air | asphere |
| 10 | 2.2275 | 0.4123 | 1.661 / 20.37 | element 5, asphere |
| 11 | 0.626 | 0.311 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.585 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.059552E-01 | -3.224134E-01 | 2.30228E-01 | -4.743223E-02 | -6.401284E-02 | 2.631158E-02 | 0 |
| 2 | 0 | 5.503921E-01 | 2.184241E-01 | -2.81511E+00 | 8.605305E+00 | -1.189825E+01 | 6.288743E+00 | 0 |
| 4 | 0 | -1.290856E-01 | -2.945636E-01 | 3.529981E-01 | -4.686549E+00 | -1.75494E-11 | 0 | 0 |
| 5 | 0 | -3.540881E-02 | -4.234039E-01 | 1.969118E+00 | -7.414402E+00 | 1.335492E+01 | -1.773782E+01 | 9.567404E+00 |
| 6 | 0 | -2.45956E-01 | -1.462461E-01 | 9.258197E-01 | -2.428746E+00 | 2.869132E+00 | -1.633924E+00 | 0 |
| 7 | 0 | -2.204086E-01 | 4.549858E-02 | 5.741983E-03 | -8.750047E-02 | 2.592506E-02 | -9.325691E-03 | 0 |
| 8 | 0 | 2.020024E-01 | -2.392408E-02 | -1.934852E-02 | -2.396617E-03 | -4.570524E-03 | 8.177319E-03 | -8.888745E-04 |
| 9 | -3.126439 | -1.368117E-01 | 5.011033E-02 | 2.856037E-02 | 2.045263E-02 | -2.645529E-03 | -3.052112E-03 | -7.328891E-04 |
| 10 | 0 | -2.353418E-01 | -5.806997E-03 | 7.79133E-03 | -1.55184E-03 | -1.325272E-03 | 6.260107E-04 | 1.526873E-04 |
| 11 | -5.026717 | -9.658245E-02 | 1.863431E-02 | -8.691693E-04 | -7.186789E-04 | 5.086275E-05 | 4.546487E-06 | 2.36293E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 55.6 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
