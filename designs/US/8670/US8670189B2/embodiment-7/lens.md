# Miniature camera lens, 4 elements, 2.18 mm, f/2.46

- lens: US8670189B2/embodiment-7
- source: US8670189B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.46
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.18 mm at f/2.46, with a
half field of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.061 | air | stop |
| 2 | 1.19987 | 0.395 | 1.544 / 55.9 | element 1, asphere |
| 3 | -11.8889 | 0.2 | air | asphere |
| 4 | -2.65335 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 9.9073 | 0.206 | air | asphere |
| 6 | -2.41605 | 0.564 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.43631 | 0.052 | air | asphere |
| 8 | -99.9998 | 0.315 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.5008 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.393417 | -2.8216E-02 | -7.04027E-01 | 3.8218E+00 | -1.49109E+01 | -2.51566E+00 | -3.04066E-02 | 0 |
| 3 | -4.09287 | -2.96863E-01 | -1.31761E+00 | 1.46662E+00 | -5.02991E+00 | -3.54547E-01 | -8.49596E+00 | 0 |
| 4 | -5.30108 | -4.03215E-01 | -2.39171E+00 | 2.65407E+00 | 4.92089E+00 | -1.36228E+00 | 0 | 0 |
| 5 | -1 | 1.23939E-01 | -7.08558E-01 | -1.06139E+00 | 5.68839E+00 | -3.78851E+00 | 0 | 0 |
| 6 | 2.48276 | 1.37479E-01 | 4.13538E-01 | 2.09736E+00 | -1.37248E+01 | 2.60175E+01 | -1.5666E+01 | -1.46605E+00 |
| 7 | -3.35855 | -6.25589E-01 | 1.27189E+00 | -9.89974E-01 | 7.83736E-01 | 1.45599E+00 | -1.272E+00 | -7.22381E-01 |
| 8 | -1 | -1.59791E-01 | -5.70436E-02 | 2.99312E-01 | -1.58391E-01 | -7.15635E-03 | 2.22177E-02 | -3.58926E-03 |
| 9 | -6.56596 | -3.10577E-01 | 3.29111E-01 | -3.26627E-01 | 2.24707E-01 | -9.4151E-02 | 1.9952E-02 | -1.2794E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.28 | mm | 0.0262 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.89 | mm | 0.00712 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.91 | mm | 0.00728 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
