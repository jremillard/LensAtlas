# Miniature camera lens, 3 elements, 3.621 mm, f/3.62

- lens: US8427759B2/example-4
- source: US8427759B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.621
- f_number: 3.62
- half_field_deg: 25.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 3.621 mm at f/3.62, with a half field of 25.79 degrees.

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
- Half field: 25.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 0.817 | 0.5 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 1.651 | 0.3694 | air | asphere |
| 4 | -3.006 | 0.3 | 1.6142 / 26 | element 2, asphere |
| 5 | 15.697 | 0.7083 | air | asphere |
| 6 | 1.62 | 0.62 | 1.6142 / 26 | element 3, asphere |
| 7 | 1.38 | 0.35 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.2 |  |
| 9 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.9156504 | -2.001875E-01 | 1.3852E-01 | -4.868637E-01 | -7.798491E+00 | 0 | 0 | 0 |
| 3 | -3.106284 | 4.166545E-01 | -6.22874E-02 | 6.554742E+00 | -1.423451E+01 | 5.774142E+01 | 0 | 0 |
| 4 | 22.24686 | -6.05712E-01 | 2.680953E+00 | -1.045722E+01 | 2.191227E+01 | -1.356551E+01 | 0 | 0 |
| 5 | 0 | -7.601373E-01 | 3.334531E+00 | -9.723123E+00 | 1.683559E+01 | -1.50109E+01 | 5.837649E+00 | 0 |
| 6 | -10.35029 | -1.045628E-01 | -2.940384E-01 | 2.507408E-01 | 1.091151E-01 | -1.173489E-01 | -1.263306E-01 | 9.2099E-02 |
| 7 | -0.1189318 | -4.099832E-01 | 7.581204E-02 | -4.964783E-03 | 5.659021E-03 | -1.126572E-02 | 3.011777E-03 | -4.222558E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.621 | mm | 0.0145 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
