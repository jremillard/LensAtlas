# Miniature camera lens, 5 elements, 2.208 mm, f/1.8

- lens: US9684150B2/embodiment-5
- source: US9684150B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.208
- f_number: 1.8
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.208 mm at
f/1.8, with a half field of 39 degrees.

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
- Half field: 39.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.052 | air | stop |
| 2 | 3.115213466 | 0.478 | 1.544 / 55.53 | element 1, asphere |
| 3 | -2.816045023 | 0 | air | asphere |
| 4 | infinity | 0.026 | air |  |
| 5 | 4.175837038 | 0.25 | 1.636 / 23.89 | element 2, asphere |
| 6 | 1.224904538 | 0.128 | air | asphere |
| 7 | 2.446900118 | 0.463 | 1.544 / 55.53 | element 3, asphere |
| 8 | 135.7577408 | 0.135 | air | asphere |
| 9 | -1.445858148 | 0.597 | 1.544 / 55.53 | element 4, asphere |
| 10 | -0.690709966 | 0.025 | air | asphere |
| 11 | 0.846414147 | 0.32 | 1.642 / 22.46 | element 5, asphere |
| 12 | 0.502380913 | 0.391 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.13 |  |
| 14 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -89.99882 | 4.250502E-01 | -1.879788E+00 | 5.717732E+00 | -1.15925E+01 | 2.216392E+01 | -4.468135E+01 | 2.44192E+01 |
| 3 | 8.475342 | 2.052782E-01 | 1.148658E-01 | -4.691372E+00 | 1.01235E+01 | -6.686096E+00 | -3.424434E+00 | 3.663105E+00 |
| 5 | -88.23128 | -1.702864E-01 | 4.757948E-01 | -4.028659E+00 | 1.793327E+00 | 7.815489E+00 | -3.152712E+00 | -1.030583E+01 |
| 6 | -6.716217 | -4.154931E-01 | 1.337415E+00 | -3.258356E+00 | -1.387396E+00 | 1.312269E+01 | -1.267465E+01 | 2.111782E+00 |
| 7 | -73.27785 | 4.681922E-02 | -1.178816E+00 | 4.874982E+00 | -1.553189E+01 | 2.502227E+01 | -1.545791E+01 | 1.356465E+00 |
| 8 | -89.98098 | -2.016512E-01 | 5.16871E-01 | -1.000841E+00 | 9.876487E-02 | 9.056878E-01 | -6.246901E-01 | 1.157762E-01 |
| 9 | 0.7414423 | 4.225488E-01 | -5.676837E-01 | 2.160569E+00 | -4.998174E+00 | 6.419815E+00 | -4.186805E+00 | 1.123191E+00 |
| 10 | -2.604345 | -3.502765E-01 | 1.548773E+00 | -4.665547E+00 | 8.037296E+00 | -7.398381E+00 | 3.633115E+00 | -7.52542E-01 |
| 11 | -8.234021 | 5.410736E-02 | -2.798837E-01 | -1.158842E-01 | 6.866828E-01 | -7.385909E-01 | 3.495183E-01 | -6.299377E-02 |
| 12 | -3.995475 | -8.210487E-02 | -1.082485E-01 | 1.433799E-01 | -7.155699E-02 | 1.002214E-02 | 3.401108E-03 | -9.603108E-04 |

| surface | A18 |
|---|---|
| 2 | 3.562005E+01 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.20754 | mm | 0.00883 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78828 | mm | 0.0223 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.79977 | mm | 0.0224 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.55826 | mm | 0.0365 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.89326 | mm | 0.0151 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.00837 | mm | 0.0241 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
