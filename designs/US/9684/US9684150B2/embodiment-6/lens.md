# Miniature camera lens, 5 elements, 2.209 mm, f/1.78

- lens: US9684150B2/embodiment-6
- source: US9684150B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.209
- f_number: 1.78
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.209 mm at
f/1.78, with a half field of 39 degrees.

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
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.011 | air | stop |
| 2 | 6.206854657 | 0.468 | 1.544 / 55.53 | element 1, asphere |
| 3 | -1.616269652 | 0 | air | asphere |
| 4 | infinity | 0.025 | air |  |
| 5 | 6.636968173 | 0.3 | 1.636 / 23.89 | element 2, asphere |
| 6 | 1.179304517 | 0.123 | air | asphere |
| 7 | 2.040054702 | 0.487 | 1.544 / 55.53 | element 3, asphere |
| 8 | -27.65286704 | 0.149 | air | asphere |
| 9 | -1.269501904 | 0.601 | 1.544 / 55.53 | element 4, asphere |
| 10 | -0.613362495 | 0.025 | air | asphere |
| 11 | 1.017418082 | 0.32 | 1.642 / 22.46 | element 5, asphere |
| 12 | 0.518342213 | 0.372 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.13 |  |
| 14 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -89.99999 | -7.521938E-03 | 6.824657E-02 | -1.94546E+00 | 4.288723E+00 | 9.509888E+00 | -4.468135E+01 | 2.44192E+01 |
| 3 | 3.283235 | 7.359727E-01 | -3.022971E+00 | 9.175496E+00 | -1.620823E+01 | 1.327148E+01 | -3.424434E+00 | 3.663105E+00 |
| 5 | -89.76833 | 2.878814E-01 | -3.001331E+00 | 1.305175E+01 | -3.166391E+01 | 3.21865E+01 | -3.152712E+00 | -1.030583E+01 |
| 6 | -2.155152 | -5.54057E-01 | 1.629312E-01 | 4.056583E+00 | -1.462135E+01 | 2.101989E+01 | -1.267465E+01 | 2.111782E+00 |
| 7 | -29.6686 | 1.379872E-01 | -2.009886E+00 | 5.919263E+00 | -1.071696E+01 | 1.256156E+01 | -7.397207E+00 | 1.356465E+00 |
| 8 | -89.99498 | 1.987619E-02 | 3.402836E-01 | -2.078229E+00 | 2.89047E+00 | -1.582764E+00 | 1.764704E-01 | 1.157762E-01 |
| 9 | 0.4022092 | 4.252486E-01 | 3.140912E-01 | -3.638896E-01 | -2.556758E+00 | 6.889024E+00 | -6.52235E+00 | 2.232256E+00 |
| 10 | -2.6995 | -1.764889E-01 | 5.28023E-01 | -1.331801E+00 | 1.890863E+00 | -7.246761E-01 | -4.728985E-01 | 3.170624E-01 |
| 11 | -13.45587 | 2.351024E-01 | -8.444606E-01 | 1.051604E+00 | -7.890996E-01 | 3.345425E-01 | -6.974297E-02 | 3.983163E-03 |
| 12 | -4.746877 | -1.814758E-02 | -2.140491E-01 | 2.895671E-01 | -2.160525E-01 | 9.372459E-02 | -2.209037E-02 | 2.17136E-03 |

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
| f | focal length |  | 2.20917 | mm | 0.00884 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.39936 | mm | 0.0192 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.28897 | mm | 0.0183 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.49999 | mm | 0.028 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.64225 | mm | 0.0131 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.1814 | mm | 0.0175 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
