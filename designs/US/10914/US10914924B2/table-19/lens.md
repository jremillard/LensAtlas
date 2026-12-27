# Miniature camera lens, 4 elements, 1.041 mm

- lens: US10914924B2/table-19
- source: US10914924B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.041
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing module". It has 4 elements and 8 aspheric surfaces. The focal length is 1.041 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -600 | air | stop in the patent |
| 2 | infinity | -0.02 | air | 1 in the patent, stop |
| 3 | 0.890166851 | 0.21 | 1.545 / 55.96 | 2 in the patent, element 1, asphere |
| 4 | -29.11040115 | -0.01 | air | 3 in the patent, asphere |
| 5 | infinity | 0.116 | air | 4 in the patent |
| 6 | 10.67765398 | 0.17 | 1.642 / 22.46 | 5 in the patent, element 2, asphere |
| 7 | 4.977771922 | 0.049 | air | 6 in the patent, asphere |
| 8 | -1.191436932 | 0.349 | 1.545 / 55.96 | 7 in the patent, element 3, asphere |
| 9 | -0.248990674 | 0.03 | air | 8 in the patent, asphere |
| 10 | -38.085237212 | 0.176 | 1.642 / 22.46 | 9 in the patent, element 4, asphere |
| 11 | 0.372574476 | 0.152 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.517 / 64.13 | 11 in the patent |
| 13 | infinity | 0.185 | air | 12 in the patent |
| 14 | infinity | 0.005 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.106629 | 8.291155E-01 | -2.398799E+01 | 1.825378E+02 | -6.211133E+02 | -4.719066E+02 | 0 | 0 |
| 4 | 0.0000002994179 | -6.401113E-01 | -1.265726E+01 | 8.457286E+01 | -2.157875E+02 | -6.2036E+02 | 0 | 0 |
| 6 | -77.88754 | -4.958114E+00 | 1.299769E+02 | -2.736977E+03 | 2.908537E+04 | -1.499597E+05 | 2.992026E+05 | 0 |
| 7 | -34.40335 | -1.875957E+00 | 8.56848E+01 | -1.279044E+03 | 8.661312E+03 | -2.875274E+04 | 3.764871E+04 | 0 |
| 8 | -0.8522097 | -4.878227E-01 | 1.291242E+02 | -1.979689E+03 | 1.456076E+04 | -5.97592E+04 | 1.351676E+05 | -1.329001E+05 |
| 9 | -4.735945 | -2.490377E+00 | 1.524149E+02 | -4.841033E+03 | 8.053747E+04 | -7.936887E+05 | 4.811528E+06 | -1.762293E+07 |
| 10 | -22.77155 | 1.672704E+01 | -3.260722E+02 | 3.373231E+03 | -2.177676E+04 | 8.951687E+04 | -2.363737E+05 | 3.983151E+05 |
| 11 | -0.8039778 | -7.613206E+00 | 3.374046E+01 | -1.368453E+02 | 4.049486E+02 | -9.711797E+02 | 1.942574E+03 | -2.876356E+03 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 3.579891E+07 | -3.094006E+07 |
| 10 | -4.090689E+05 | 2.056724E+05 |
| 11 | 2.562386E+03 | -9.943657E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04102 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.587 | mm | 0.0127 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.569 | mm | 0.117 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.51 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.569 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
