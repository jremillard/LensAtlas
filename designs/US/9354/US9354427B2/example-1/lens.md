# Miniature camera lens, 6 elements, 3.03 mm, f/2.2

- lens: US9354427B2/example-1
- source: US9354427B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.03 mm at f/2.2, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.155 | air | stop |
| 2 | 1.3421 | 0.428 | 1.544 / 55.57 | element 1, asphere |
| 3 | 27.1744 | 0.058 | air | asphere |
| 4 | 7.87 | 0.19 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.8165 | 0.171 | air | asphere |
| 6 | 1.8016 | 0.231 | 1.535 / 56.16 | element 3, asphere |
| 7 | 2.6007 | 0.425 | air | asphere |
| 8 | -1.9249 | 0.477 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.6143 | 0.017 | air | asphere |
| 10 | 2.7974 | 0.285 | 1.535 / 56.16 | element 5, asphere |
| 11 | 0.7122 | 0.258 | air | asphere |
| 12 | -3.4643 | 0.195 | 1.535 / 56.16 | element 6, asphere |
| 13 | -89.9982 | 0.15 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.4059 | -5.184E-02 | 6.259E-02 | -5.653E-01 | 6.498E-01 | 9.296E-01 | -2.958E+00 |
| 3 | 0 | -3.08E-01 | 1.952E+00 | -7.994E+00 | 1.798E+01 | -2.561E+01 | 1.557E+01 |
| 4 | 0 | -5.306E-01 | 3.57E+00 | -1.227E+01 | 2.451E+01 | -3.265E+01 | 2.091E+01 |
| 5 | -19.01 | -1.049E-01 | 1.608E+00 | -4.242E+00 | 6.137E+00 | -6.943E+00 | 4.411E+00 |
| 6 | 0 | -4.49E-01 | 4.557E-01 | -5.831E-01 | 1.13E+00 | -8.414E-01 | 0 |
| 7 | 0 | -1.814E-01 | 1.438E-02 | -2.13E-01 | 4.676E-01 | 0 | 0 |
| 8 | 0 | 8.579E-02 | 4.806E-02 | -7.654E-02 | -1.554E-01 | 1.153E-01 | 0 |
| 9 | -4.452 | -2.844E-01 | 3.402E-01 | -1.496E-01 | 1.02E-01 | -6.663E-02 | 7.988E-03 |
| 10 | 0 | -3.134E-01 | 5.972E-02 | 1.988E-02 | -1.261E-02 | 3.362E-03 | -3.499E-04 |
| 11 | -8.959 | -2.23E-01 | 1.048E-01 | -4.726E-02 | 1.489E-02 | -2.397E-03 | 6.854E-05 |
| 12 | 0 | 4.489E-02 | -2.651E-03 | -4.166E-05 | -3.777E-05 | 0 | 0 |
| 13 | 0 | -6.882E-03 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
