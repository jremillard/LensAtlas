# Wide-angle lens, 5 elements, 1.88 mm, f/2.3

- lens: US10942338B2/example-1
- source: US10942338B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.3
- half_field_deg: 55.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 1.88 mm at f/2.3, with a half field of 55.3 degrees.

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
- Half field: 55.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2568 | 1.535 / 55.66 | element 1, asphere |
| 2 | 4.5177 | 0.4798 | air | asphere |
| 3 | infinity | 0.0632 | air | stop |
| 4 | infinity | 0.5958 | 1.544 / 55.86 | element 2, asphere |
| 5 | -1.2084 | 0.0674 | air | asphere |
| 6 | 3.3206 | 0.2361 | 1.661 / 20.37 | element 3, asphere |
| 7 | 1.8521 | 0.2516 | air | asphere |
| 8 | -3.3911 | 0.8345 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.6513 | 0.1591 | air | asphere |
| 10 | 2.5945 | 0.4123 | 1.661 / 20.37 | element 5, asphere |
| 11 | 0.6913 | 0.2932 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5853 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.075078E-01 | -3.210729E-01 | 2.379824E-01 | -5.795117E-02 | -6.401284E-02 | 2.631158E-02 | 0 |
| 2 | 0 | 5.527307E-01 | 2.472758E-01 | -2.801227E+00 | 8.43232E+00 | -1.189825E+01 | 6.288743E+00 | 0 |
| 4 | 0 | -1.281723E-01 | -2.970712E-01 | 3.628194E-01 | -4.983293E+00 | -1.75509E-11 | 0 | 0 |
| 5 | 0 | -3.502152E-02 | -4.296651E-01 | 1.94449E+00 | -7.486488E+00 | 1.335492E+01 | -1.773782E+01 | 9.567404E+00 |
| 6 | 0 | -2.474628E-01 | -1.491982E-01 | 9.354364E-01 | -2.442315E+00 | 2.869132E+00 | -1.633924E+00 | 0 |
| 7 | 0 | -2.197102E-01 | 4.638156E-02 | 3.133876E-03 | -8.981735E-02 | 2.592506E-02 | -9.325691E-03 | 0 |
| 8 | 0 | 2.04024E-01 | -2.913462E-02 | -2.178116E-02 | -1.379789E-03 | -3.151513E-03 | 9.701339E-03 | -1.465593E-03 |
| 9 | -2.987321 | -1.340013E-01 | 5.507618E-02 | 3.224398E-02 | 2.31133E-02 | -1.08024E-03 | -3.024153E-03 | -1.51994E-03 |
| 10 | 0 | -2.087611E-01 | -8.908683E-03 | 8.97563E-03 | -2.940599E-03 | -2.07412E-03 | 6.2009E-04 | 3.987836E-04 |
| 11 | -5.217331 | -9.601694E-02 | 1.977222E-02 | -1.723209E-03 | -5.408552E-04 | 5.35048E-05 | 4.044158E-06 | 9.798293E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 55.3 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
