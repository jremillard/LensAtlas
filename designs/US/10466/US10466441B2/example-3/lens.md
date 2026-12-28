# Miniature camera lens, 7 elements, 3.37 mm, f/2.3

- lens: US10466441B2/example-3
- source: US10466441B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.3
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 3.37 mm at f/2.3, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.68 | 0.386 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.599 | 0.104 | air | stop, asphere |
| 3 | 3 | 0.626 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -1.962 | 0.078 | air | asphere |
| 5 | -3.345 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 2.882 | 0.238 | air | asphere |
| 7 | -2.871 | 0.452 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.267 | 0.05 | air | asphere |
| 9 | 11.98 | 0.486 | 1.6355 / 24 | element 5, asphere |
| 10 | 9.931 | 0.17 | air | asphere |
| 11 | 4.056 | 0.3 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.372 | 0.157 | air | asphere |
| 13 | -23.911 | 0.31 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 2.38 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.414 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.241E-02 | 1.518E-01 | -6.952E-01 | 8.909E-01 | -4.931E-01 | -1.811E-01 | 2.666E-01 |
| 2 | 0 | -2.275E-01 | 3.836E-01 | -3.017E+00 | 6.945E+00 | -4.983E+00 | -2.666E+00 | 4.176E+00 |
| 3 | 0 | -1.432E-01 | -1.337E-01 | -6.04E-01 | 1.794E+00 | -6.104E-01 | -7.571E-01 | 2.584E-01 |
| 4 | 0 | -1.073E-01 | -5.463E-02 | -4.255E-03 | 5.463E-01 | -6.893E-01 | -1.21E-02 | 1.85E-01 |
| 5 | 0 | -2.576E-01 | -4.667E-01 | 1.903E+00 | -2.336E+00 | 6.689E-01 | 7.776E-01 | -4.608E-01 |
| 6 | 0 | -7.944E-02 | -4.418E-01 | 1.276E+00 | -1.711E+00 | 8.974E-01 | 6.691E-02 | -1.087E-01 |
| 7 | 0 | 2.513E-01 | -1.421E-01 | 1.263E-01 | -1.827E-02 | -4.186E-01 | 5.029E-01 | -1.843E-01 |
| 8 | 0 | 1.919E-01 | 7.248E-02 | 1.153E-01 | -6.76E-02 | -2.09E-02 | -5.478E-03 | 9.951E-03 |
| 9 | 0 | -1.001E-01 | 9.987E-02 | -9.297E-02 | 1.434E-02 | 1.058E-05 | -2.628E-03 | 2.872E-03 |
| 10 | 0 | -1.569E-01 | 5.735E-02 | -1.942E-02 | -9.047E-03 | 1.646E-03 | 4.727E-04 | 5.869E-04 |
| 11 | 0 | -2.248E-01 | 1.366E-03 | 2.158E-02 | 1.515E-04 | 6.444E-04 | -3.185E-05 | -2.051E-04 |
| 12 | 0 | -1.554E-01 | 2.774E-02 | 2.233E-03 | -2.424E-03 | -2.127E-04 | 1.357E-04 | 1.991E-05 |
| 13 | 0 | -1.038E-01 | 9.883E-02 | -4.721E-02 | 1.096E-02 | -3.591E-03 | 1.353E-03 | -1.801E-04 |
| 14 | 0 | -1.99E-01 | 1.305E-01 | -6.81E-02 | 2.478E-02 | -5.877E-03 | 7.925E-04 | -4.58E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
