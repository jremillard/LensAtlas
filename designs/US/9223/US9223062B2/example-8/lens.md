# Miniature camera lens, 4 elements, 2.88 mm, f/2.04

- lens: US9223062B2/example-8
- source: US9223062B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.04
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.88 mm at f/2.04, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.482 | 0.664 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -3.7 | 0.03 | air | 2 in the patent, asphere |
| 4 | -5.672 | 0.3 | 1.6142 / 25.58 | 3 in the patent, element 2, asphere |
| 5 | 3.316 | 0.438 | air | 4 in the patent, asphere |
| 6 | -3.21 | 0.79 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.76 | 0.042 | air | 6 in the patent, asphere |
| 8 | 4.049 | 0.456 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.693 | 0.4 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.472 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.443 | -9.323E-02 | 9.938E-02 | -7.424E-01 | 1.288E+00 | -1.298E+00 | 0 | 0 |
| 3 | 0 | 4.145E-01 | -2.681E+00 | 5.531E+00 | -5.699E+00 | 2.194E+00 | 0 | 0 |
| 4 | 0 | 5.052E-01 | -2.932E+00 | 6.109E+00 | -6.255E+00 | 2.679E+00 | 0 | 0 |
| 5 | -2.349 | 2.376E-01 | -5.38E-01 | 8.28E-01 | -5.005E-01 | 1.407E-01 | 0 | 0 |
| 6 | 5.171 | 1.332E-01 | -3.095E-01 | 5.975E-01 | -1.107E+00 | 1.524E+00 | -1.165E+00 | 3.814E-01 |
| 7 | -4.155 | -1.932E-01 | 1.213E-01 | -8.208E-02 | 5.938E-02 | -4.85E-02 | 6.635E-02 | -2.551E-02 |
| 8 | 0 | -3.046E-01 | 9.85E-02 | 6.31E-03 | -8.129E-04 | -3.81E-03 | 1.244E-03 | -1.192E-04 |
| 9 | -4.974 | -1.577E-01 | 9.657E-02 | -4.791E-02 | 1.579E-02 | -3.248E-03 | 3.556E-04 | -1.434E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
